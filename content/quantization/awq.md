---
title: "AWQ"
---
Activation-aware quantization rescales channels to protect weights associated with salient activations. Efficient inference depends on matching packed kernels.

## Try it locally

Compare a four-bit checkpoint to its higher precision parent using deterministic prompts, peak memory and prefill timings.

## What can go wrong

A loader may unpack into a larger dtype. Measure resident memory and verify the selected backend.

[Technical reference](https://huggingface.co/docs/transformers/en/quantization/overview)
