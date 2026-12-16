---
title: "Policy optimization"
---
PPO collects responses under an older policy and constrains updates using a clipped probability ratio. Language training can also penalize divergence from a frozen reference.

## Understand one clipped update

A rollout contains a prompt, sampled tokens, the old policy's token log probabilities, estimated values and a reward. An advantage estimates how much better a sampled action was than the expected outcome. Divide new action probability by old action probability to get the likelihood ratio. In practice exponentiate the difference between log probabilities.

For ratio r, advantage A and a clip width of 0.2, maximize the smaller of rA and clip(r, 0.8, 1.2)A. With A = 2 and r = 1.5, the terms are 3 and 2.4. The clipped term removes incentive for further increases from this sample. With A = −2 the smaller value is −3, so raising the probability of this poor action still incurs a penalty.

## Keep two comparisons separate

The old policy generated the current rollout. The frozen reference usually anchors behavior to an earlier supervised checkpoint across many rollouts. Clipping controls one local update. A divergence penalty discourages cumulative drift. Log both reference divergence and the fraction of samples reaching the clip region.

Start with an automatically verifiable task. Grade answer correctness and syntax independently and manually inspect high-reward outliers. A rising reward with falling independent accuracy suggests the model is exploiting the scorer. If preference pairs are already available and no online feedback is needed, a direct preference experiment removes the rollout and value-model machinery.

## Try it locally

Use a toy formatting reward with a separate correctness score. Record reward, reply length, divergence and held-out correctness after each rollout batch.

## What can go wrong

A policy can satisfy a format check with an empty answer. Stop when independent quality drops even if reward rises.

## Connections

[Direct preference optimization](../../post-training/direct-preference-optimization/) · [Reinforcement Learning](../../tasks/reinforcement-learning/)

[Further reading online](https://arxiv.org/abs/1707.06347)
