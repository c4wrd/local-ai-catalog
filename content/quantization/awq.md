---
title: "AWQ"
---
Activation-aware quantization rescales channels to protect weights associated with salient activations. Efficient inference depends on matching packed kernels.

## Why activation magnitude matters

A linear output is a sum of products. The error introduced by rounding a weight is multiplied by the corresponding input activation. If two weight errors both equal 0.02 but the activations are 1 and 50, their contributions to output error are 0.02 and 1. A channel with frequent large activations may merit extra protection.

Before rounding, multiply a weight column by a positive factor and divide its input channel by the same factor. In exact arithmetic their product is unchanged. After grouped quantization the rounding pattern changes. A calibration search chooses scales that reduce output distortion while retaining a regular packed representation.

## Design a calibration check

Collect a short mix of prompt types that resembles deployment, including long documents and rare symbols if they matter. Keep a separate evaluation set. Compare the same layer outputs or final logits on held-out inputs before measuring end-to-end answer quality. Avoid selecting calibration samples from the final test set.

A quality drop isolated to code may justify different examples for the calibration pass. A general speed regression despite good accuracy points instead toward kernel dispatch, unsupported group size or unpacking overhead. Preserve the backend version and packing configuration with the artifact.

## Work through a channel rescaling

Take a two-input linear layer with x = (10, 1) and weights (0.14, 0.83). The exact output is 2.23. With an illustrative shared rounding grid of 0.1, rounding the weights to (0.1, 0.8) gives 1.8. The first channel's small error is multiplied by ten.

Now scale the first weight by five to 0.70 and divide the corresponding input by five to 2. The exact result is unchanged. Rounding the new weights to (0.7, 0.8) gives 2.2. The error falls from 0.43 to 0.03 on this input. This toy calculation isolates the motivation for protecting salient channels. Actual AWQ selects scales using representative activations, grouped quantizer ranges and output comparisons. A fixed grid does not reproduce the complete method.

## Watch the surrounding graph

A scale introduced on one branch must be counterbalanced where that activation is produced or consumed. If a normalized hidden state feeds query, key and value projections, independently rescaling its channels for one consumer can disturb the others. A conversion implementation must preserve the unquantized function before assessing quantization loss. First test the transformed dense graph against the original, then enable packed weights. This separates a broken algebraic transformation from expected rounding differences.

## Try it locally

Compare a four-bit checkpoint to its higher precision parent using deterministic prompts, peak memory and prefill timings.

## What can go wrong

A loader may unpack into a larger dtype. Measure resident memory and verify the selected backend.

## Connections

[GPTQ](../../quantization/gptq/) · [Regression testing](../../evaluation/regression-testing/)

[Further reading online](https://huggingface.co/docs/transformers/en/quantization/overview)
