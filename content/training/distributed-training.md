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

## Try it locally

With four workers, two sequences per worker and eight accumulation steps, one update sees 64 sequences. Compare tokens per second to a single device at the same effective batch.

## What can go wrong

Use a distributed sampler with a new epoch seed. Duplicated samples across workers reduce the effective batch diversity.

## Connections

[Gradient accumulation](../../training/gradient-accumulation/) · [Multiple GPUs](../../hardware/multiple-gpus/)

[Further reading online](https://pytorch.org/docs/stable/notes/ddp.html)
