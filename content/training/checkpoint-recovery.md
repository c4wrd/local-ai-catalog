---
title: "Checkpoint recovery"
---
Resuming training needs model, optimizer, scheduler, data position, random state and any mixed-precision scaler. An inference export usually omits several of these.

## Try it locally

Save after update 20, continue to 22 and record batch IDs and losses. Restart from 20 and compare both steps. Write to a temporary location before marking a checkpoint complete.

## What can go wrong

A resumed run can repeat samples if the shuffled iterator restarts. Validate the next batch before spending a full training budget.

[Technical reference](https://pytorch.org/tutorials/beginner/saving_loading_models.html)
