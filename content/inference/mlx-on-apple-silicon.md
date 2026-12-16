---
title: "MLX on Apple Silicon"
---
MLX uses unified memory shared with the OS. Lazy evaluation means an operation can be scheduled before its results are materialized.

## Try it locally

Use mlx_lm.generate --model ./model --prompt Hello with a converted checkpoint. Time complete generation and watch system memory pressure while extending context.

## What can go wrong

Swap can make a technically loadable model unusably slow. Leave room for the OS and record conversion settings.

[Technical reference](https://github.com/ml-explore/mlx-lm)
