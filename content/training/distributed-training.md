---
title: "Distributed training"
---
Data parallel workers hold replicas and average gradients. Sharding partitions model state when a replica no longer fits. Communication can outweigh arithmetic for short steps.

## Try it locally

With four workers, two sequences per worker and eight accumulation steps, one update sees 64 sequences. Compare tokens per second to a single device at the same effective batch.

## What can go wrong

Use a distributed sampler with a new epoch seed. Duplicated samples across workers reduce the effective batch diversity.

[Technical reference](https://pytorch.org/docs/stable/notes/ddp.html)
