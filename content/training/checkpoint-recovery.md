---
title: "Checkpoint recovery"
---
Resuming training needs model, optimizer, scheduler, data position, random state and any mixed-precision scaler. An inference export usually omits several of these.

## Define a consistent save boundary

The simplest checkpoint occurs immediately after an optimizer update and gradient reset. At that point the model parameters, optimizer moments, learning-rate schedule and consumed sample count agree. A mid-accumulation save must also preserve gradient buffers and the microbatch index, or deliberately replay the partial update.

A useful checkpoint directory contains separate weights, training state, dataset manifest, resolved configuration and a completion marker written last. The marker should identify the update number and hashes of the files it certifies. Save the tokenizer and any adapter parent revision alongside them. Keep the previous good checkpoint until the replacement passes a load test.

## Resume rehearsal

1. Start from fixed sample IDs. After update 20 save Python, NumPy, CPU and accelerator random states used by the program.
2. Log the next two batches, learning rates, loss values and a few parameter norms. These are the reference continuation.
3. Create a new process. Reconstruct modules, optimizer and scheduler before restoring their states. Restore random states after initialization and position the data loader at the first unconsumed example.
4. Compare sample IDs first. If they match but the learning rate differs, check step numbering. If only numerical values drift, check dropout, kernel determinism, precision and reduction order.

When state is sharded, verify that every worker completed its part. Changing worker count can require an explicit resharding step. Treat optimizer files using Python serialization as trusted-code artifacts and keep them separate from portable inference files.

## Diagnose optimizer state by its effect on the next update

Adam-like optimizers accumulate a moving average of gradients and another of squared gradients. A restored model with fresh optimizer state can produce exactly the same first forward result but take a different update. Similarly, an accidentally reset schedule might look normal until the first scheduled learning-rate change. A prediction fixture verifies inference. A continuation fixture verifies training state.

Use a test with no dropout and three fixed batches. Save immediately after batch one. Continue uninterrupted on batches two and three. In the second process compare the following at each boundary.

| First difference | Most informative check |
| --- | --- |
| Input IDs before batch two | Sampler cursor, epoch seed and worker prefetch |
| Loss before backward | Model dtype, training mode and random state |
| Gradient before clipping | Loss denominator, scaling and accumulation |
| Weights after optimizer step | Moment buffers, optimizer step count and learning rate |
| Only the next learning rate | Scheduler reconstruction and step ordering |

## Record a commit point for a save

Write a new immutable directory per update. Finish each shard, compute its digest and publish a small completion record only after all required files are present. A recovery job should enumerate valid completion records instead of loading whichever directory has the newest timestamp. Local renames on the same filesystem can make a completed directory visible atomically. Object-store prefixes are different. A multipart upload finishing for one object says nothing about the other shards. Write the manifest last and retain the prior manifest until a fresh-process recovery succeeds.

## Try it locally

Save after update 20, continue to 22 and record batch IDs and losses. Restart from 20 and compare both steps. Write to a temporary location before marking a checkpoint complete.

## What can go wrong

A resumed run can repeat samples if the shuffled iterator restarts. Validate the next batch before spending a full training budget.

## Connections

[Integrity checks](../../preservation/integrity-checks/) · [Distributed training](../../training/distributed-training/)

[Further reading online](https://pytorch.org/tutorials/beginner/saving_loading_models.html)
