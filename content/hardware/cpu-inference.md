---
title: "CPU inference"
---
Token decoding often streams most dense weights once per token. Sustained memory bandwidth gives a rough upper bound for single-stream speed.

## Try it locally

At 40 GB/s and four GB of weights, the ideal bandwidth ceiling is about ten tokens per second. Sweep thread count and compare warm results.

## What can go wrong

More threads can saturate memory channels. Exclude first-load disk activity from steady-state timings.

[Technical reference](https://huggingface.co/docs/transformers/en/kv_cache)
