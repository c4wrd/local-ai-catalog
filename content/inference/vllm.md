---
title: "vLLM"
---
Continuous batching schedules tokens across active requests. Paged cache allocation reduces waste from reserving a full context per request.

## Try it locally

Run vllm serve ./model --host 127.0.0.1 --max-model-len 2048 on supported hardware. Compare one and four concurrent requests using identical output limits.

## What can go wrong

High aggregate throughput can hide poor time to first token. Record both median and tail latency.

[Technical reference](https://docs.vllm.ai/en/latest/)
