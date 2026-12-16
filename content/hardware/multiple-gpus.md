---
title: "Multiple GPUs"
---
Layer placement transfers activations between devices. Tensor parallelism splits individual operations and synchronizes more frequently.

## Map the bottleneck before splitting

If a model already fits on one GPU, two independent replicas can serve separate queues without exchanging activations. This improves aggregate capacity but leaves one request's latency largely unchanged. If a model exceeds one card, splitting contiguous layers reduces the number of boundaries crossed. Tensor parallelism divides work within a layer and typically requires frequent collective communication.

Suppose an activation has shape (1, 2048, 4096) in BF16. A full prompt crossing a layer boundary transfers 16 MiB. During decode the same boundary transfers about 8 KiB per token. Small transfers can be dominated by synchronization latency even when their byte count looks insignificant.

## Plan for asymmetry

For a 24 GiB card and a 12 GiB card, subtract runtime overhead and expected cache on each separately. If those costs are 4 and 3 GiB, the usable weight budgets are 20 and 9 GiB. A 26 GiB model may fit a 18/8 split but fail a 13/13 split. Check whether the engine supports unequal placement and whether embeddings or the output head must stay on a specific device.

Measure prompt latency, decode latency and requests per minute. If utilization alternates between cards, a serial layer split may be functioning correctly even though both cards are rarely busy at once.

## Choose between replicas and a single distributed engine

Imagine two GPUs that can each run the same checkpoint independently. One request requires 400 milliseconds of prefill and two seconds of decoding. Two independent replicas can finish two simultaneous requests in roughly 2.4 seconds if they do not compete for host resources. Splitting one request across the two cards would need to reduce its service time below 1.2 seconds to beat that aggregate throughput while serving requests serially. For one interactive user, however, a smaller latency improvement might still be valuable.

Record the objective before benchmarking. Measure per-request time to first token, tokens per second after the first token, aggregate completions per minute, maximum concurrent context and the slowest device's peak memory. The best configuration for one long prompt may be the worst for a queue of short requests.

## Check uneven resource placement

A layer split based solely on parameter counts may miss device-specific allocations. The first device can host the input embedding table, while the last may contain a large output projection and sampling workspace. Attention caches are often allocated alongside their corresponding layers. Under tensor parallelism, divisibility constraints can prevent evenly splitting query heads, KV heads or expert groups. Verify the engine's supported parallel degree with the actual architecture.

Run a one-device baseline on a smaller member of the family if the full model cannot fit. This isolates basic loader and driver issues from inter-device communication. Preserve topology and device order in the benchmark record.

## Try it locally

Benchmark the same model on one device and two devices where possible. Track interconnect traffic, first-token delay and batch throughput.

## What can go wrong

Two cards do not form a transparent contiguous memory pool. Budget cache and temporary space on each rank.

## Connections

[Distributed training](../../training/distributed-training/) · [vLLM](../../inference/vllm/)

[Further reading online](https://pytorch.org/docs/stable/notes/cuda.html)
