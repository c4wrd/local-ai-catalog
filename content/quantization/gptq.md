---
title: "GPTQ"
---
GPTQ quantizes weights using calibration activations to estimate the effect of rounding. It compensates for some errors through remaining weights.

## Why nearest rounding can be suboptimal

Consider one output row W and a calibration matrix X containing observed inputs as columns. The layer aims to keep WX close to its quantized counterpart QX. The quantity to reduce is the sum of squared output differences over those inputs. Two weights that multiply highly correlated features can partially compensate for one another's rounding errors.

For example, a two-weight row (0.46, 0.46) applied to input (1, 1) gives 0.92. On an illustrative integer grid independent rounding gives (0, 0). If the first coordinate is fixed at zero, shifting the remaining weight toward 0.92 and rounding to one gives output 1. This works for correlated features but would behave differently on (1, −1). Representative inputs determine whether compensation helps.

## Read conversion settings

GPTQ uses approximate second-order information derived from calibration activations. Damping stabilizes computations when the activation matrix is poorly conditioned. Group size controls scale sharing. Activation ordering can change which columns are quantized first and what the loader must support.

Save the bit width, group size, ordering, calibration data description, source revision and packing implementation. Compare held-out loss and downstream errors with a dense reference. A loader accepting a file extension alone is insufficient evidence of compatibility with its packing scheme.

## Inspect the effect of correlated calibration inputs

Return to weights (0.46, 0.46). A rounding choice that preserves output on (1, 1) can introduce a large error on (1, −1). Compute the discrepancy for several input distributions using simple squared error.

```python
def output(w, x):
    return sum(a*b for a,b in zip(w,x))
def error(rounded, samples):
    original = (0.46, 0.46)
    return sum((output(original,x)-output(rounded,x))**2
               for x in samples)/len(samples)
for inputs in [[(1,1)], [(1,-1)], [(1,1),(1,-1)]]:
    print(error((0,0), inputs), error((0,1), inputs))
```

For the first input, (0,1) performs better. For the second, (0,0) preserves the cancellation exactly. For the mixed distribution, the average errors are approximately 0.4232 and 0.5032. The preferred rounding has changed with the sample distribution.

A useful calibration report therefore includes the proportion of each data source, actual tokenizer revision, document truncation length and sampling seed. A model serving long code completions may encounter activation patterns absent from short chat snippets. Compare the two groups independently before attributing a quality gap to the headline bit width.

## Try it locally

Use a representative calibration set. Compare group sizes 64 and 128 under the same kernel and record validation loss and tokens per second.

## What can go wrong

A calibration corpus dominated by prose can miss code-related activation patterns. Evaluate the actual deployment mix.

## Connections

[AWQ](../../quantization/awq/) · [Precision budgets](../../quantization/precision-budgets/)

[Further reading online](https://huggingface.co/docs/transformers/en/quantization/overview)
