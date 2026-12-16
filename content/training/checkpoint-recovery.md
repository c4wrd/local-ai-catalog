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

## Try it locally

Save after update 20, continue to 22 and record batch IDs and losses. Restart from 20 and compare both steps. Write to a temporary location before marking a checkpoint complete.

## What can go wrong

A resumed run can repeat samples if the shuffled iterator restarts. Validate the next batch before spending a full training budget.

## Connections

[Integrity checks](../../preservation/integrity-checks/) · [Distributed training](../../training/distributed-training/)

[Further reading online](https://pytorch.org/tutorials/beginner/saving_loading_models.html)
