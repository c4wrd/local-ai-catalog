---
title: "Embeddings"
---
An embedding lookup selects a learned vector by integer ID. Contextual representations emerge after mixing these vectors across positions. A retrieval model additionally learns which whole sequences should lie close together.

## Which representation should you save?

A token table with 50,000 rows and 768 columns contains 38.4 million scalar values. Looking up ID 42 retrieves row 42 without multiplying by a large one-hot vector. Two occurrences of that ID begin with the same lookup. Position and neighboring words can subsequently move their hidden states apart.

For search, store the **final representation expected by the retrieval model**. Some encoders train a special first token to summarize the passage. Others average non-padding states or use the last valid token. Applying the wrong pooling rule can leave vector dimensions unchanged while destroying ranking quality.

## A pooling calculation

Suppose valid tokens produce (2, 0) and (0, 4) and a padding position produces (9, 9). Multiply rows by the attention mask (1, 1, 0), sum and divide by two valid tokens. The pooled vector is (1, 2). Its unit vector is about (0.447, 0.894). A unit query (0, 1) has cosine similarity 0.894 with this passage. Including padding instead tilts the vector toward the first dimension.

Save a short sentence, its token IDs, pooling rule, vector dimension and expected nearest neighbor as an index fixture. Compare cosine agreement within a tolerance after changing precision. Reject all-padding rows explicitly because dividing by zero can contaminate an entire batch. A zero vector has undefined cosine similarity.

## Separate a change in direction from a change in length

Suppose one encoder returns (3, 4) for a document and a new export returns (6, 8). Both normalized vectors are (0.6, 0.8). A cosine index sees no difference. An unnormalized dot-product index doubles the score of that document against every fixed query. If a model was trained to encode relevance partly through magnitude, normalizing at deployment can remove useful information.

A text index needs a stricter compatibility check than comparing the number of dimensions. Keep a handful of query–document triples. Include a correct match, a similar but incorrect answer and an unrelated record. Record the score difference between the first two. After a conversion, inspect pairs whose margin changes sign. Tiny numerical differences matter most at near ties.

## Test an indexing migration

1. Freeze the old index. Re-embed a small sample using the new runtime. Compare norms, nonfinite values, pairwise scores and top neighbors.
2. If both query and document vectors changed, compare old–old, new–new and new-query–old-document combinations. A good new–new result with poor mixed results calls for a complete index rebuild and an atomic switch.
3. Preserve old and new query prefixes. A retrieval encoder may expect different task instructions for questions and passages. Accidentally exchanging these inputs can look like a precision regression.
4. Retain the original documents, segment offsets and permissions. A vector-only backup is insufficient for rebuilding with a revised encoder.

The [retrieval experiment](../../practicals/retrieval-lab/) gives a reproducible lexical control. If both lexical and learned search miss the same answer, inspect the corpus and chunking before tuning the encoder.

## Try it locally

Compare the representation of bank in river bank and central bank. The lookup may match exactly while late hidden states differ. Match token offsets before comparing.

## What can go wrong

Different checkpoints use different coordinate systems. Rebuild the entire index when switching embedding models.

## Connections

[Vector indexes](../../retrieval/vector-indexes/) · [Feature Extraction](../../tasks/feature-extraction/)

[Further reading online](https://arxiv.org/abs/1706.03762)
