---
title: "Multiple GPUs"
---
Layer placement transfers activations between devices. Tensor parallelism splits individual operations and synchronizes more frequently.

## Try it locally

Benchmark the same model on one device and two devices where possible. Track interconnect traffic, first-token delay and batch throughput.

## What can go wrong

Two cards do not form a transparent contiguous memory pool. Budget cache and temporary space on each rank.

[Technical reference](https://pytorch.org/docs/stable/notes/cuda.html)
