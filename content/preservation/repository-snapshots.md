---
title: "Repository snapshots"
---
A repository commit identifies a particular tree. A deployable copy also needs dependencies such as a base model, processor, voice assets or tokenizer from another repository.

## Read the directory before selecting files

For a native Transformers model, start with the configuration, tokenizer data, special-token mapping and any chat template. Preserve generation defaults if present. For a sharded checkpoint, the weight index maps tensor names to individual files. Collect every distinct target in that map. A processor may need image normalization or audio feature settings. An adapter generally needs its parent separately.

A Diffusers pipeline can have a root model index plus independent scheduler, text encoder, tokenizer, denoiser and decoder folders. A flat selection containing only the largest tensor file is rarely a complete pipeline. A GGUF collection instead often lists multiple alternative quantizations. Read the file notes on the model record before selecting a representation.

## Find missing weight shards

```python
import json
from pathlib import Path

root = Path("./model")
for index in root.rglob("*.index.json"):
    mapping = json.loads(index.read_text()).get("weight_map", {})
    names = set(mapping.values())
    missing = sorted(n for n in names if not (index.parent / n).is_file())
    print(index, len(names), "missing", missing)
```

An empty result can also mean there was no index. Check the selected format first. Verify file hashes, then load the directory on a clean machine with the network unavailable. Confirm that files are real blobs rather than short Git LFS pointer text. Preserve a known prompt, expected token IDs and a small output fixture with the runtime.

## Try it locally

Resolve the full commit before downloading. Collect configuration, generation defaults, tokenizer and every shard named in the chosen weight index. Verify local loading with networking disabled.

## What can go wrong

Hub cache snapshots may contain symlinks into a shared blob directory. Dereference them or preserve the complete cache structure.

## Connections

[Integrity checks](../../preservation/integrity-checks/) · [Dependency preservation](../../preservation/dependency-preservation/) · [Model explorer](../../catalog/)

[Further reading online](https://huggingface.co/docs/huggingface_hub/en/guides/download)
