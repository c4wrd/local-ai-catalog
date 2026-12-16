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

## Size an index before choosing a storage format

For one million passages each represented by 768 float32 values, the raw matrix needs 3.072 decimal GB. Switching to 16-bit storage halves the payload. A separate array of one million 64-bit document IDs adds 8 MB. A graph with an average of 32 four-byte neighbor IDs per vector adds about 128 MB before higher layers, allocator overhead and implementation-specific structures. Stored source text and metadata need their own budget.

A system retaining 128 patch vectors per page has a very different footprint. Ten thousand pages × 128 patches × 128 dimensions × two bytes is about 327.68 MB. A flattened index must still map each patch to its page and bounding region. Record whether similarity is computed per patch or per complete page when reporting query speed.

## Make updates reversible

Assign a content digest to each source and an index version to the embedding model, chunker and normalization recipe together. On a document change, create new passages and mark old IDs retired. Verify a sample of known queries against the new collection before switching readers. A deleted passage that survives in a retrieval cache can still appear in answers after the vector was removed. Invalidate result caches, local copies and stale page previews according to the data-retention policy.

Use a small exhaustive reference on each new release. If approximate neighbors drift while exhaustive results stay stable, tune the index. If both drift, check embedding and chunking changes first.

## Try it locally

For 100000 vectors of dimension 384, float32 data alone uses 153.6 MB. Measure top-ten overlap with a brute-force baseline before tuning graph search.

## What can go wrong

Save the embedding revision, prompt prefixes and normalization with the index. Reusing a stale index can produce plausible but irrelevant matches.

## Connections

[Embeddings](../../foundations/embeddings/) · [Sentence Similarity](../../tasks/sentence-similarity/)

[Further reading online](https://arxiv.org/abs/2005.11401)
