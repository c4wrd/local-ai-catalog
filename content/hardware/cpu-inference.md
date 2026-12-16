---
title: "CPU inference"
---
Token decoding often streams most dense weights once per token. Sustained memory bandwidth gives a rough upper bound for single-stream speed.

## Separate two workloads

Prompt processing handles many positions together. It can reuse a weight matrix across several input vectors, so arithmetic throughput and batch settings matter. Single-stream decoding processes one new position at a time and frequently reads much of the model again. This is why a fast prompt benchmark can coexist with slow interactive output.

For a first measurement, place the checkpoint on a local disk and close competing memory-intensive applications. Record physical core count, memory channels, installed RAM, operating system, executable version, model digest and context size. On a machine with multiple CPU sockets, remote memory traffic can matter more than adding threads.

## Benchmark thread count

```bash
for n in 1 2 4 8; do
  llama-bench -m ./model.gguf -ngl 0 -t "$n" -p 256 -n 64 -r 3
done
```

This example uses a llama.cpp build with llama-bench. The prompt test covers 256 tokens and generation covers 64. Record the prompt and generation rows separately. If four and eight threads are nearly tied, prefer the lower thread count for an interactive desktop. Check for sustained speed after the processor warms up. Large drops under load can reflect thermal limits, swapping or other processes reading memory.

## Try it locally

At 40 GB/s and four GB of weights, the ideal bandwidth ceiling is about ten tokens per second. Sweep thread count and compare warm results.

## What can go wrong

More threads can saturate memory channels. Exclude first-load disk activity from steady-state timings.

## Connections

[llama.cpp](../../inference/llama.cpp/) · [Precision budgets](../../quantization/precision-budgets/)

[Further reading online](https://huggingface.co/docs/transformers/en/kv_cache)
