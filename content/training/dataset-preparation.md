---
title: "Dataset preparation"
---
A training record needs provenance, use rights, a stable identifier and a normalized representation. Split related records together before creating token windows.

## Try it locally

Hash normalized documents, group near duplicates by source and assign groups to train or validation. Inspect ten decoded samples after packing and compare source shares by tokens.

## What can go wrong

A long document can dominate a corpus even if document counts look balanced. Keep a record of exclusions and sampling weights.

[Technical reference](https://huggingface.co/docs/transformers/en/tasks/language_modeling)
