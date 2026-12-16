---
title: "Distributed training"
---
Data parallel workers hold replicas and average gradients. Sharding partitions model state when a replica no longer fits. Communication can outweigh arithmetic for short steps.

## Choose which state to split

| Strategy | Stored locally | Main communication |
| --- | --- | --- |
| Replicated data parallel | Full model, gradients and optimizer | Reduce gradients across ranks |
| Fully sharded | Portions of weights, gradients and optimizer | Gather layer weights and scatter reduced gradients |
| Tensor parallel | Slices of large operations | Combine partial results inside layers |
| Pipeline parallel | Contiguous groups of layers | Transfer activations and gradients at stage boundaries |

A rank is one participating process. World size counts participating processes. Start with one process per device. If a complete training replica fits, replication usually gives the easiest reference for debugging. Sharding reduces persistent memory but temporarily materializes larger tensors during computation.

## Check the arithmetic

Four ranks each process two 512-token sequences per microbatch and accumulate eight times. That is 32,768 input positions per update. If only half are supervised, the loss represents 16,384 targets. Count real targets on each rank. A simple average of per-rank averages is biased if those counts differ. For a reducer that averages gradients over ranks, multiply each rank's summed loss by world size divided by the total target count.

At a save boundary, have every rank reach the same synchronization points. A conditional branch that skips a collective on one rank can leave all the others waiting. When diagnosing a stall, log rank, step and last completed operation. Compare sample IDs across workers before attributing a suspicious speedup to hardware.

## Model the communication cost

A simple ring all-reduce divides the gradient array into chunks, reduces them around the ring and then distributes the reduced result. With N ranks and a gradient payload of G bytes per rank, each rank sends about 2 × (N − 1) / N × G bytes in the idealized ring algorithm. It receives a similar volume. Actual libraries can choose a different algorithm and overlap communication with backward computation.

Suppose 100 million trainable parameters produce two-byte gradients and four ranks share the work. Each gradient array is 200 MB. The estimated send volume per rank is 300 MB per synchronization. At a sustained 10 GB/s outbound rate this alone takes roughly 30 milliseconds before accounting for latency, contention and overlap. A microbatch needing 10 milliseconds of computation is unlikely to scale efficiently if every backward pass synchronizes separately.

## Accumulate without redundant synchronization

A distributed wrapper can expose a no-sync context to skip gradient reduction on intermediate microbatches. Include **both** the forward and backward pass in that context, then perform a normal pass for the final microbatch. Every rank must agree on the synchronization boundary. If one worker has an empty local target set, a local early return can leave others waiting on a reduction. Design the data pipeline so distributed steps proceed consistently and compute the global valid-token denominator.

Measure throughput at one, two and four devices and divide by the single-device rate times device count. A speedup of 2.8 on four devices gives 70% scaling efficiency. Include the same amount of validation and saving in a separate end-to-end time comparison.

## Try it locally

With four workers, two sequences per worker and eight accumulation steps, one update sees 64 sequences. Compare tokens per second to a single device at the same effective batch.

## What can go wrong

Use a distributed sampler with a new epoch seed. Duplicated samples across workers reduce the effective batch diversity.

## Connections

[Gradient accumulation](../../training/gradient-accumulation/) · [Multiple GPUs](../../hardware/multiple-gpus/)

[Further reading online](https://pytorch.org/docs/stable/notes/ddp.html)
