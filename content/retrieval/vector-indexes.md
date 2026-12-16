---
title: "Vector indexes"
---
Exact search scores every vector. Approximate indexes trade recall for query speed. Unit-normalized vectors make inner products equal cosine similarity.

## Build an exact reference first

Normalize document and query vectors identically. The dot product of two unit vectors equals cosine similarity. For unit vectors, squared Euclidean distance is 2 minus twice the dot product. Both measures therefore give the same ranking if sorting directions are correct.

```python
from math import sqrt
def unit(v):
    norm = sqrt(sum(x*x for x in v))
    if norm == 0:
        raise ValueError("zero embedding")
    return [x/norm for x in v]
docs = {"north":[0,1], "east":[1,0], "diagonal":[1,1]}
query = unit([1,2])
scores = {k:sum(a*b for a,b in zip(query,unit(v),strict=True))
          for k,v in docs.items()}
print(sorted(scores, key=scores.get, reverse=True))
```

The diagonal wins with about 0.949, then north at 0.894. This small case catches reversed sorting and missing normalization.

## Choose an index

An exhaustive scan is simple to validate and often sufficient for a small collection. A graph index such as HNSW stores neighbor links and explores promising regions. Increasing search effort usually improves agreement with exhaustive search at a latency cost. Inverted files partition vectors and inspect a configurable number of nearby partitions. Both require additional metadata and maintenance.

For each test query compare the approximate top ten against the exact top ten. Eight common IDs give 0.8 recall relative to the exact index. This measures search approximation. Human relevance judgments are still needed to evaluate the encoder.

## Try it locally

For 100000 vectors of dimension 384, float32 data alone uses 153.6 MB. Measure top-ten overlap with a brute-force baseline before tuning graph search.

## What can go wrong

Save the embedding revision, prompt prefixes and normalization with the index. Reusing a stale index can produce plausible but irrelevant matches.

## Connections

[Embeddings](../../foundations/embeddings/) · [Sentence Similarity](../../tasks/sentence-similarity/)

[Further reading online](https://arxiv.org/abs/2005.11401)
