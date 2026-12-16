---
title: "KV cache"
---
Autoregressive decoding retains key and value vectors for each past position. For a conventional dense cache multiply two by layers, KV heads, head width, positions, batch and bytes per element.

## Account for every dimension

For each decoded token, every attention layer computes a key and value. Future queries reuse these vectors. The query itself need not be retained for future tokens. A cache reduces repeated computation on the prefix while introducing persistent memory that grows as a conversation continues.

```python
def cache_gib(lengths, layers=32, kv_heads=8, width=128, size=2):
    return 2 * layers * kv_heads * width * size * sum(lengths) / 2**30

print(cache_gib([8192]))           # 1.0
print(cache_gib([8192,4096,4096])) # 2.0
```

Here size is bytes per stored scalar, independent of how the model weights are quantized. For ordinary multi-head attention replace kv_heads with the query head count. A grouped model with 32 query heads and eight KV heads consumes one quarter of the equivalent 32-head cache.

## Allocation policy changes the measured result

A static cache can allocate all positions for every batch entry up front. A paged cache grows in blocks. With 16-token blocks, requests of 17 and 31 tokens each occupy two blocks, reserving 64 positions for 48 actual tokens. Prefix sharing may reduce repeated storage for identical prompts. Sliding-window layers may retain only recent tokens. Check which layers use each policy before multiplying one formula across the whole stack.

## Turn a deployment into a cache estimate

{{< experiment "memory" >}}

## Account for shared prefixes and branching

Suppose eight simultaneous requests share the same 2,048-token prefix and each adds another 512 tokens. Without sharing, 20,480 token positions are stored. An ideal shared-prefix cache needs 2,048 + 8 × 512 = 6,144 positions. At 128 KiB per position this is 768 MiB instead of 2.5 GiB. Real savings depend on exact token identity, cache block boundaries, eviction and whether the runtime enables prefix sharing.

A common prefix cannot be reused across arbitrary model revisions or adapters. Even if token IDs match, changing model parameters can change internal key and value vectors. Runtimes must isolate cache entries by the model state and any other input that affects the sequence. Test a switch between two adapters with identical prompts and compare with fresh-process outputs.

## Recognize cache-related latency

A long prompt can be slow during prefill even when subsequent generation is smooth. A long running conversation can instead show growing delay per output token as each new query reads more past keys. Test several prefix lengths at fixed output length. Log the first token separately, then compare the median gap between subsequent tokens. A sudden cliff at a particular length can indicate a runtime allocation threshold or offload boundary rather than gradual attention growth.

## Try it locally

With 32 layers, eight KV heads, width 128 and two-byte values, each position costs 128 KiB. An 8192-token sequence consumes one GiB.

## What can go wrong

Count KV heads rather than query heads for grouped attention. Sliding windows and compressed caches need architecture-specific accounting.

## Connections

[Context windows](../../language/context-windows/) · [vLLM](../../inference/vllm/)

[Further reading online](https://huggingface.co/docs/transformers/en/kv_cache)
