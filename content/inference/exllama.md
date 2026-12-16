---
title: "ExLlama"
---
ExLlamaV2 specializes in supported quantized decoder models on GPUs. EXL2 can allocate different bit budgets across layers using calibration data.

## Identify the checkpoint contract

EXL2 is a mixed-precision weight representation used by ExLlamaV2. A conversion can assign different precisions to parts of a projection according to the measured effect on calibration data. A label such as 4.0 bpw describes a target average bits per weight. It cannot specify the exact size of every tensor or the precision of the attention cache.

Inspect the local directory for configuration, tokenizer, weight shards and any index. Preserve conversion settings and the original architecture name. Check the installed engine generation and supported model list before assuming that a newer architecture or another backend can consume the same packed data.

## Compare conversions

Take two exports from one parent revision. At a nominal 8 billion weights, moving from 4 to 5 bits adds roughly one decimal GB before packing overhead. Allocate the intended cache first and check whether the extra bit would force context reduction. Use identical rendered token IDs for a prose completion, a numeric extraction task and a code fixture. Compare token agreement, answer validity and warm decoding throughput.

If the engine fails while building a kernel, isolate the software environment with a known compatible small checkpoint. If it fails during tensor loading, inspect missing shard names and architecture support. These failures call for different remedies.

## Try it locally

Compare two EXL2 conversions at fixed context and batch size. Log actual file bytes, warm decode speed and held-out loss after conversion.

## What can go wrong

An average bit rate hides higher precision components. Check runtime and kernel compatibility before storing only a converted copy.

## Connections

[GPTQ](../../quantization/gptq/) · [GPU selection](../../hardware/gpu-selection/)

[Further reading online](https://github.com/turboderp-org/exllamav2)
