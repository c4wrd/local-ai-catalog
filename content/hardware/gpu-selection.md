---
title: "GPU selection"
---
Capacity sets the largest resident workload while bandwidth and kernel support influence speed. Training requires extra state for gradients and optimizer moments.

## Try it locally

On an 8 GB card start with a small quantized model. At 16 or 24 GB test larger contexts or batches separately. Measure peak allocation after warmup and a full request.

## What can go wrong

Driver reservations reduce usable capacity. Check NVIDIA CUDA or AMD ROCm support for the exact card and runtime before buying.

[Technical reference](https://pytorch.org/docs/stable/notes/cuda.html)
