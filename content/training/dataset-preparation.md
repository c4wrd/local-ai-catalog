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

## Audit one row before scaling

A helpful internal format is one JSON object per line. Keep stable, non-sensitive provenance IDs separate from user-visible text. A record for the [routing experiment](../../practicals/train-a-decoder/) might contain these fields.

```json
{"id":"ticket-017","group":"invoice-family-03","source":"synthetic-v1","split":"train","input":"Check my invoice today","target":"Billing"}
```

Before packing, validate required fields and detect cross-split leakage. This miniature checker makes intentionally strict assumptions about the accepted schema. Run it on data you generated or have permission to process.

```python
import json
from pathlib import Path

def inspect_rows(path):
    seen, groups = set(), {}
    for n, line in enumerate(Path(path).read_text().splitlines(), 1):
        row = json.loads(line)
        if row["split"] not in {"train", "valid", "test"}:
            raise ValueError((n, "bad split"))
        if row["id"] in seen or not row["target"].strip():
            raise ValueError((n, "duplicate id or empty answer"))
        seen.add(row["id"])
        previous = groups.setdefault(row["group"], row["split"])
        if previous != row["split"]:
            raise ValueError((n, "group leaked across splits"))
    return len(seen), len(groups)
```

Exact IDs cannot catch duplicates created by scraping several versions of the same article. Compare sets of short word sequences and review high-overlap pairs. Group likely copies before resplitting. Preserve exceptions such as standard legal phrases separately from duplicated substantive answers. A similarity threshold chosen on short English prose may remove distinct code snippets with similar boilerplate.

## Try it locally

Hash normalized documents, group near duplicates by source and assign groups to train or validation. Inspect ten decoded samples after packing and compare source shares by tokens.

## What can go wrong

A long document can dominate a corpus even if document counts look balanced. Keep a record of exclusions and sampling weights.

## Connections

[Pretraining](../../training/pretraining/) · [Preference datasets](../../post-training/preference-datasets/)

[Further reading online](https://huggingface.co/docs/transformers/en/tasks/language_modeling)
