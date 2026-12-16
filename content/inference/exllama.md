---
title: "ExLlama"
---
ExLlamaV2 specializes in supported quantized decoder models on GPUs. EXL2 can allocate different bit budgets across layers using calibration data.

## Try it locally

Compare two EXL2 conversions at fixed context and batch size. Log actual file bytes, warm decode speed and held-out loss after conversion.

## What can go wrong

An average bit rate hides higher precision components. Check runtime and kernel compatibility before storing only a converted copy.

[Technical reference](https://github.com/turboderp-org/exllamav2)
