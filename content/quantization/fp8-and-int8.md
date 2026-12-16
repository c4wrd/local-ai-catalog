---
title: "FP8 and INT8"
---
FP8 allocates bits to exponent and mantissa. INT8 represents integer levels with scaling factors. Dynamic range and hardware support determine which performs better.

## Try it locally

Check whether a checkpoint quantizes weights alone or activations too. Compare outlier-heavy prompts with a higher precision baseline and inspect invalid logits.

## What can go wrong

Unsupported accelerators may upcast tensors and lose the expected speed benefit.

[Technical reference](https://huggingface.co/docs/transformers/en/quantization/overview)
