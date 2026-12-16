---
title: "Dataset preparation"
---
A training record needs provenance, use rights, a stable identifier and a normalized representation. Split related records together before creating token windows.

## Keep provenance through every transformation

Start with an immutable source identifier, collection date, terms, language, source group and original text. Derived rows should point to their parents. Keep an exclusion reason for removed records. This allows reconstruction of a training run and removal of all descendants of a disputed source.

Normalize line endings and inspect whitespace changes before hashing. Lowercasing may be useful for approximate duplicate detection but can change the meaning of code. Use a separate comparison key. Group exact copies, revised versions, translations and records from the same conversation before assigning splits.

```python
from hashlib import sha256

def split(group):
    bucket = int.from_bytes(sha256(group.encode()).digest()[:4], "big") % 100
    return "train" if bucket < 90 else "valid" if bucket < 95 else "test"

assert split("manual-17") == split("manual-17")
```

Hash the stable group ID, never a changing row number. The proportions are expectations over groups. A few very long groups can distort token shares. For forecasts or time-sensitive data, use chronological cutoffs instead.

## Audit the actual training distribution

Suppose 900 short notes contain 100 tokens each and 100 manuals contain 9,000 each. Manuals represent 10% of documents but about 91% of tokens. A uniform sweep over packed tokens will mostly train on manuals. Count tokens after template rendering, truncation and loss masking. Compare raw, retained and supervised counts by source. Inspect both random records and the longest retained examples before starting an expensive run.

## Try it locally

Hash normalized documents, group near duplicates by source and assign groups to train or validation. Inspect ten decoded samples after packing and compare source shares by tokens.

## What can go wrong

A long document can dominate a corpus even if document counts look balanced. Keep a record of exclusions and sampling weights.

## Connections

[Pretraining](../../training/pretraining/) · [Preference datasets](../../post-training/preference-datasets/)

[Further reading online](https://huggingface.co/docs/transformers/en/tasks/language_modeling)
