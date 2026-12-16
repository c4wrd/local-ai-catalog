---
title: "Adapter merging"
---
Merging adds the scaled adapter update into base weights. This simplifies deployment but removes the ability to switch adapters cheaply.

## Try it locally

Reload the pinned base in higher precision, attach the adapter and compare fixed-input logits before and after merge_and_unload. Export the tokenizer alongside the merged model.

## What can go wrong

Quantization introduces rounding. Quantize once after the merge where possible and retain the original adapter and configuration for recovery.

[Technical reference](https://huggingface.co/docs/peft/en/developer_guides/lora)
