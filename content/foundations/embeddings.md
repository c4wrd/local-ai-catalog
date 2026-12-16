---
title: "Embeddings"
---
An embedding lookup selects a learned vector by integer ID. Contextual representations emerge after mixing these vectors across positions. A retrieval model additionally learns which whole sequences should lie close together.

## Try it locally

Compare the representation of bank in river bank and central bank. The lookup may match exactly while late hidden states differ. Match token offsets before comparing.

## What can go wrong

Different checkpoints use different coordinate systems. Rebuild the entire index when switching embedding models.

[Technical reference](https://arxiv.org/abs/1706.03762)
