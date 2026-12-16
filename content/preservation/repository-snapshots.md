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

## Inspect the candidate set before acquisition

The [file-set planner](../../practicals/storage-plan/) starts from the exact paths observed in a particular revision. It offers a provisional subset for each inventoried repository. A selection that looks sensible in aggregate can still contain a broken split or omit an external parent. Before acquisition, read the selected file list in the context of the runtime you plan to restore.

For a numbered set, check the shared prefix, denominator and sequence. For an adapter, read the parent information in adapter_config.json and establish whether a full parent revision is actually pinned. If only a moving model name is supplied, record which commit you tested. For a pipeline index, inspect each named component and verify the corresponding folder or external reference. Preserve a supported configuration for the exact precision you chose.

## Recognize a cache-only success

A local directory can load on the original machine because the library silently finds missing files in a global cache. Move only the selected tree and runtime to a clean machine or environment, with a new cache location. Keep outbound networking disabled. Use a path rather than a hosted repository ID in the actual loader call. Run an input requiring every secondary component. Inspect the failure path before adding files. This preserves a clear explanation for why each dependency was needed.

Once the clean test works, keep a manifest of the final paths, their hashes, the program version and the working request. The file budget can now be replaced with a measured recovery footprint.

## Try it locally

Resolve the full commit before downloading. Collect configuration, generation defaults, tokenizer and every shard named in the chosen weight index. Verify local loading with networking disabled.

## What can go wrong

Hub cache snapshots may contain symlinks into a shared blob directory. Dereference them or preserve the complete cache structure.

## Connections

[Integrity checks](../../preservation/integrity-checks/) · [Dependency preservation](../../preservation/dependency-preservation/) · [Model explorer](../../catalog/)

[Further reading online](https://huggingface.co/docs/huggingface_hub/en/guides/download)
