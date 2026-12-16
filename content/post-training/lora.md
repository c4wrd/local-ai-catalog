---
title: "LoRA"
---
A frozen projection W receives an update proportional to BA. With rank r, training uses r times the sum of input and output widths instead of their product. The adapter remains tied to the original checkpoint.

## Try it locally

For a 4096-square projection and rank 8, train 65536 values instead of 16777216. Inspect named modules, target query and value projections first and log the trainable fraction.

## What can go wrong

Fused projections may use different names. Verify nonzero adapter gradients and compare enabled and disabled outputs on an identical prefix.

[Technical reference](https://huggingface.co/docs/peft/en/developer_guides/lora)
