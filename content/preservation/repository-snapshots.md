---
title: "Repository snapshots"
---
A repository commit identifies a particular tree. A deployable copy also needs dependencies such as a base model, processor, voice assets or tokenizer from another repository.

## Try it locally

Resolve the full commit before downloading. Collect configuration, generation defaults, tokenizer and every shard named in the chosen weight index. Verify local loading with networking disabled.

## What can go wrong

Hub cache snapshots may contain symlinks into a shared blob directory. Dereference them or preserve the complete cache structure.

[Technical reference](https://huggingface.co/docs/huggingface_hub/en/guides/download)
