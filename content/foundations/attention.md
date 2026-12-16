---
title: "Attention"
---
Queries score keys by dot product divided by the square root of head width. Softmax converts scores to weights over values. Full attention compares every query position with every key.

## Try it locally

At length 4096 one head has about 16.8 million score entries. Double length and estimate how much temporary memory a naive implementation needs. Compare a fused kernel using the same inputs.

## What can go wrong

Mask excluded keys before softmax. A row with every key excluded may produce undefined values.

[Technical reference](https://arxiv.org/abs/1706.03762)
