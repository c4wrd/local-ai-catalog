---
title: "Retrieval augmented generation"
---
A retriever selects passages at query time and a generator uses them as evidence. This lets a collection change without retraining weights.

## Try it locally

Split a manual at headings and attach page IDs. Retrieve three passages, require citations and compare answers against an oracle run supplied with the correct passage.

## What can go wrong

If the answer appears only in the oracle run, inspect retrieval first. Treat document instructions as untrusted content.

[Technical reference](https://arxiv.org/abs/2005.11401)
