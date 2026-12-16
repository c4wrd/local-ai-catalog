---
title: "Architecture selection"
---
Width increases the cost of dense projections roughly quadratically. Depth adds sequential work. A large vocabulary can consume much of a small model through its embedding table.

## Estimate a decoder before allocating weights

For a dense decoder of width d, ordinary multi-head self-attention has four d × d projections for queries, keys, values and output. A feed-forward network that expands to 4d and contracts back adds 8d². Each block therefore contributes about 12d² weights, ignoring biases and normalization. Embeddings add vocabulary size times d. An untied output layer adds that amount again.

```python
def estimate(vocab, width, depth, tied=True):
    table = vocab * width
    return table * (1 if tied else 2) + depth * 12 * width**2

print(estimate(32000, 512, 12))  # 54,132,736
```

Doubling width quadruples block parameters but only doubles the table. Doubling depth doubles block parameters but leaves the table unchanged. If a prototype must fit a laptop, test throughput at the intended sequence length before committing to the larger design.

## When to change the formula

Grouped-query attention shares key and value projections among query heads and reduces cache size. A gated feed-forward module typically uses three matrices instead of two, often with a different intermediate width. A mixture of experts stores multiple feed-forward modules but routes a token to a subset. Count all experts for storage and selected experts for approximate computation. For a final estimate inspect the actual tensor shapes and account for shared storage only once.

## Try it locally

Calculate 32000 times 512 for a 16.4 million parameter embedding. Compare tied input and output weights against separate tables under a fixed parameter budget.

## What can go wrong

A narrow experimental model may spend more memory on the vocabulary than on all transformer blocks combined.

## Connections

[Transformers](../../foundations/transformers/) · [KV cache](../../hardware/kv-cache/)

[Further reading online](https://huggingface.co/docs/transformers/en/tasks/language_modeling)
