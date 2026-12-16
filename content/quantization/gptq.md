---
title: "GPTQ"
---
GPTQ quantizes weights using calibration activations to estimate the effect of rounding. It compensates for some errors through remaining weights.

## Try it locally

Use a representative calibration set. Compare group sizes 64 and 128 under the same kernel and record validation loss and tokens per second.

## What can go wrong

A calibration corpus dominated by prose can miss code-related activation patterns. Evaluate the actual deployment mix.

[Technical reference](https://huggingface.co/docs/transformers/en/quantization/overview)
