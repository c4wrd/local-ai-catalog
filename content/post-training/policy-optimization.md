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

## Follow one short rollout

Suppose a three-action episode receives rewards [0, 0, 1]. With discount 0.9 the Monte Carlo returns from the three positions are [0.81, 0.9, 1]. Let the value model have predicted [0.7, 0.8, 0.95]. Subtraction gives sample advantages [0.11, 0.10, 0.05]. The final action produced the explicit reward, but earlier decisions receive credit because they led to it.

With a different task, the same final reward could follow a nearly guaranteed success. If the initial state already has an expected return of 0.95, receiving only 0.81 from that state yields a negative advantage. Positive final reward does not imply every sampled action should become more likely.

## Monitor reward quality

For each rollout preserve prompt ID, response length, task score, auxiliary bonuses, reference divergence and termination reason. Record the distribution of rewards rather than only the mean. A collapsed policy can emit one uniformly formatted answer and collect the same bonus on every example. Plot unique answer counts and independent correctness next to reward.

Before increasing rollout volume, run the scorer on an empty response, repeated valid fragments, a correct result surrounded by contradictory text and a valid but unusually brief answer. Write expected outcomes for each. If the scorer cannot distinguish those cases, fix it first. A more efficient optimizer will otherwise find those unearned rewards faster.

## Try it locally

Use a toy formatting reward with a separate correctness score. Record reward, reply length, divergence and held-out correctness after each rollout batch.

## What can go wrong

A policy can satisfy a format check with an empty answer. Stop when independent quality drops even if reward rises.

## Connections

[Direct preference optimization](../../post-training/direct-preference-optimization/) · [Reinforcement Learning](../../tasks/reinforcement-learning/)

[Further reading online](https://arxiv.org/abs/1707.06347)
