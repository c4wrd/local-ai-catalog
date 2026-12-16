---
title: "Transformers"
---
A block mixes information across positions with attention and processes each position with a feed-forward network. Residual paths add each update to the incoming state, allowing many layers to refine a shared representation.

## Try it locally

Trace a batch of two sequences of length 16 through a width-64 block. The input and output both have shape (2,16,64). Replace the last token and compare earlier logits in evaluation mode.

## What can go wrong

Earlier logits should remain stable in a causal model. A change suggests leakage through the attention mask or active dropout.

[Technical reference](https://arxiv.org/abs/1706.03762)
