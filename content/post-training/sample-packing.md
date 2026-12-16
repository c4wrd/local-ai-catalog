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

## Try it locally

Pack two unrelated dialogues separated by end tokens. Compare the second reply loss in isolation and in the packed batch. Use isolated attention regions when independence matters.

## What can go wrong

An end token is learned text and does not enforce an attention boundary. Check the actual backend support for block masks.

## Connections

[Supervised fine-tuning](../../post-training/supervised-fine-tuning/) · [Gradient accumulation](../../training/gradient-accumulation/)

[Further reading online](https://huggingface.co/docs/trl/en/sft_trainer)
