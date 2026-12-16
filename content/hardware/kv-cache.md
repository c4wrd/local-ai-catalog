---
title: "KV cache"
---
Autoregressive decoding retains key and value vectors for each past position. For a conventional dense cache multiply two by layers, KV heads, head width, positions, batch and bytes per element.

## Try it locally

With 32 layers, eight KV heads, width 128 and two-byte values, each position costs 128 KiB. An 8192-token sequence consumes one GiB.

## What can go wrong

Count KV heads rather than query heads for grouped attention. Sliding windows and compressed caches need architecture-specific accounting.

[Technical reference](https://huggingface.co/docs/transformers/en/kv_cache)
