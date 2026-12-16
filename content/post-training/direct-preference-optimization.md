---
title: "Direct preference optimization"
---
DPO compares chosen and rejected completion log probabilities relative to a reference. It pushes the policy toward a larger relative margin using a logistic objective.

## Try it locally

Use two replies to the same prompt. Sum completion log probabilities for each under policy and frozen reference. Subtract reference margin from policy margin and apply negative log sigmoid after scaling by beta.

## What can go wrong

When policy equals reference the loss is about 0.693. Check for prompt mismatches, swapped preferences and accidental reference updates if initialization differs.

[Technical reference](https://arxiv.org/abs/2305.18290)
