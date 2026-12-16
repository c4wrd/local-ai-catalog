---
title: "Vector indexes"
---
Exact search scores every vector. Approximate indexes trade recall for query speed. Unit-normalized vectors make inner products equal cosine similarity.

## Try it locally

For 100000 vectors of dimension 384, float32 data alone uses 153.6 MB. Measure top-ten overlap with a brute-force baseline before tuning graph search.

## What can go wrong

Save the embedding revision, prompt prefixes and normalization with the index. Reusing a stale index can produce plausible but irrelevant matches.

[Technical reference](https://arxiv.org/abs/2005.11401)
