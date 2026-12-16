---
title: "Sample packing"
---
Packing fills a context block with several short examples to reduce padding. The attention mask determines whether later examples can read earlier ones.

## Draw the attention boundary

Pack two examples of three and two tokens. A standard causal mask lets the fourth token read the first three. An independent pack requires a block-diagonal causal mask. In this diagram 1 means visible to the query row and 0 means excluded. Individual library APIs can invert that Boolean convention.

```text
       A0 A1 A2 B0 B1
A0      1  0  0  0  0
A1      1  1  0  0  0
A2      1  1  1  0  0
B0      0  0  0  1  0
B1      0  0  0  1  1
```

Also prevent the logit at A2 from being trained to predict B0. In a shifted-label implementation ignore the label at B0. Reset position indices where required to match independent examples. A loss mask controls which predictions are scored. It cannot by itself prevent attention from crossing a boundary.

## Calculate the gain

With a block size of 512 and examples of lengths 300, 200 and 500, separate fixed blocks use 1,536 slots. Packing the first two together uses 1,024 slots for the same 1,000 tokens. Utilization rises from 65% to 98% before any extra separators. Measure supervised targets per second because mask construction and padding-aware kernels can change the actual gain.

## Verify isolation with an intervention

Pack two conversations A and B. Generate the per-token scores of B twice. On the second pass replace A by unrelated tokens of exactly the same length. B's labels, local positions and inputs must remain unchanged. With strict block isolation the scores of B should agree within numerical tolerance. This test catches attention leakage even when the aggregate loss appears reasonable.

Next move B to the beginning of a batch by itself. If the intervention passed but the standalone result differs, inspect position indices and any sequence-dependent preprocessing. A model with learned absolute positions can produce different outputs when the packed offset changes. Compare the first supervised token especially carefully. An off-by-one label can expose the transition between examples.

## Estimate packing waste before changing a trainer

Sort representative examples by rendered length and simulate placing each into the first open block with enough room. Include separators and reject oversize records explicitly.

```python
def remaining(lengths, limit):
    bins = []
    for n in sorted(lengths, reverse=True):
        if not 0 < n <= limit:
            raise ValueError(n)
        i = next((i for i, free in enumerate(bins) if free >= n), None)
        if i is None:
            bins.append(limit-n)
        else:
            bins[i] -= n
    return bins

print(remaining([300,200,500],512))
```

The two residual capacities are both 12. This is an offline packing heuristic. A streaming trainer with limited buffering may produce a different distribution, and sorting an entire epoch by length can change optimization order.

## Try it locally

Pack two unrelated dialogues separated by end tokens. Compare the second reply loss in isolation and in the packed batch. Use isolated attention regions when independence matters.

## What can go wrong

An end token is learned text and does not enforce an attention boundary. Check the actual backend support for block masks.

## Connections

[Supervised fine-tuning](../../post-training/supervised-fine-tuning/) · [Gradient accumulation](../../training/gradient-accumulation/)

[Further reading online](https://huggingface.co/docs/trl/en/sft_trainer)
