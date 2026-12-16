---
title: "Policy optimization"
---
PPO collects responses under an older policy and constrains updates using a clipped probability ratio. Language training can also penalize divergence from a frozen reference.

## Try it locally

Use a toy formatting reward with a separate correctness score. Record reward, reply length, divergence and held-out correctness after each rollout batch.

## What can go wrong

A policy can satisfy a format check with an empty answer. Stop when independent quality drops even if reward rises.

[Technical reference](https://arxiv.org/abs/1707.06347)
