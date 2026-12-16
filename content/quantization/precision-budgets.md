---
title: "Precision budgets"
---
A first approximation for weight bytes is parameter count multiplied by bits divided by eight. Scales, padding and uncompressed layers increase the stored size.

## Try it locally

Seven billion parameters at four bits need at least 3.5 decimal GB in the ideal dense case. Add cache, temporary buffers and a measured runtime reserve.

## What can go wrong

Sparse models may activate only a fraction of weights per token but still need all experts accessible.

[Technical reference](https://huggingface.co/docs/transformers/en/quantization/overview)
