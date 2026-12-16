---
title: "FP8 and INT8"
---
FP8 allocates bits to exponent and mantissa. INT8 represents integer levels with scaling factors. Dynamic range and hardware support determine which performs better.

## Compare two eight-bit representations

FP8 variants divide the available bits among sign, exponent and fraction. E4M3 provides more fraction bits than E5M2, while E5M2 supports a wider magnitude range. The exact handling of exceptional values depends on the format variant. Scaling is often still used to keep values in a useful range.

In symmetric INT8 quantization a common choice maps the largest absolute value to 127. For a tensor with maximum magnitude 12.7, the scale is 0.1. Values 0.04 and 0.06 reconstruct as 0 and 0.1. If an outlier increases the maximum to 127, the scale becomes 1 and both small values round to zero. Splitting the tensor into separately scaled channels may preserve detail.

## Separate the operations

Weight-only quantization stores the matrix in fewer bits while activations remain at higher precision. Weight-and-activation quantization also converts input features. Accumulation can still occur in another dtype. A checkpoint label rarely tells you all three.

Trace one layer from stored tensors to actual runtime output. Record the scale granularity and whether activation scales are computed at runtime or fixed from calibration. Compare rare large inputs and ordinary inputs. A few clipped outliers can leave average error small while changing important decisions.

## Try it locally

Check whether a checkpoint quantizes weights alone or activations too. Compare outlier-heavy prompts with a higher precision baseline and inspect invalid logits.

## What can go wrong

Unsupported accelerators may upcast tensors and lose the expected speed benefit.

## Connections

[Precision budgets](../../quantization/precision-budgets/) · [GPU selection](../../hardware/gpu-selection/)

[Further reading online](https://huggingface.co/docs/transformers/en/quantization/overview)
