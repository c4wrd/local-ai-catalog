---
title: "Attention"
---
Queries score keys by dot product divided by the square root of head width. Softmax converts scores to weights over values. Full attention compares every query position with every key.

## Work through one head

Imagine a decoder choosing between two visible positions. A query describes what the current token needs. A key describes what an earlier position offers. A value carries the information to blend into the result. Three learned projections of the hidden state produce these vectors. Different heads can use different projections, so a single layer can build several summaries in parallel.

Take a query of (2, 0) and keys (1, 0) and (0, 1). The raw scores are 2 and 0. Dividing by √2 gives 1.414 and 0. Exponentiate and divide by their sum. The first position gets approximately 80% of the weight. If the corresponding values are 10 and 30, the weighted output is roughly 14.

```python
from math import exp, sqrt
scores = [2 / sqrt(2), 0]
mass = [exp(s - max(scores)) for s in scores]
print(round(sum(w*v for w,v in zip(mass,[10,30])) / sum(mass), 2))
```

Subtracting the maximum protects against overflow without changing the proportions. In a causal pass at the first position, the second key is still in the future. Set its score to negative infinity before normalization and the output becomes exactly 10.

## Connect the calculation to an implementation

A typical layout is batch × heads × sequence × head width. Transpose only the last two axes of the key tensor for the score product. Apply softmax over keys, then multiply by values. Concatenate head outputs and pass through a learned projection. Check row sums before dropout. A coefficient describes one head at one layer and cannot by itself establish why a model chose an answer.

## Try it locally

At length 4096 one head has about 16.8 million score entries. Double length and estimate how much temporary memory a naive implementation needs. Compare a fused kernel using the same inputs.

## What can go wrong

Mask excluded keys before softmax. A row with every key excluded may produce undefined values.

## Connections

[Transformers](../../foundations/transformers/) · [KV cache](../../hardware/kv-cache/)

[Further reading online](https://arxiv.org/abs/1706.03762)
