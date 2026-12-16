---
title: "Architecture selection"
---
Width increases the cost of dense projections roughly quadratically. Depth adds sequential work. A large vocabulary can consume much of a small model through its embedding table.

## Try it locally

Calculate 32000 times 512 for a 16.4 million parameter embedding. Compare tied input and output weights against separate tables under a fixed parameter budget.

## What can go wrong

A narrow experimental model may spend more memory on the vocabulary than on all transformer blocks combined.

[Technical reference](https://huggingface.co/docs/transformers/en/tasks/language_modeling)
