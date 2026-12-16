---
title: "vLLM"
---
Continuous batching schedules tokens across active requests. Paged cache allocation reduces waste from reserving a full context per request.

## Understand the scheduler

Requests arrive with different prefix lengths and finish after different numbers of tokens. A fixed batch often waits for the longest member. Continuous batching can admit a new sequence when another finishes. The scheduler divides work between reading new prompts and extending active generations. A burst of long prompts may delay short interactive replies.

Block-based cache storage allows a logical sequence to occupy noncontiguous memory. At 16 tokens per block a 33-token sequence needs three blocks. The final block has room for 15 more tokens. A server can run out of blocks even when the model itself fits easily.

## Exercise a private endpoint

For a compatible local chat checkpoint on supported hardware, use a fixed served name. Bind to loopback and keep the initial context modest.

```bash
vllm serve ./model --served-model-name atlas --host 127.0.0.1 --max-model-len 2048
```

From a second terminal after the server reports readiness, verify the exposed model ID and submit a bounded request.

```bash
curl -fsS http://127.0.0.1:8000/v1/models
curl -fsS http://127.0.0.1:8000/v1/chat/completions -H 'Content-Type: application/json' \
  -d '{"model":"atlas","messages":[{"role":"user","content":"Name a tree."}],"max_tokens":24,"temperature":0}'
```

Port 8000 is also the default Atlas documentation port. Stop the documentation server or choose another port for vLLM. Check unsupported template errors separately from capacity errors.

## Design a realistic queue test

Select three request classes. For example, short chat uses 128 input and 64 output tokens. A retrieval question uses 2,048 input and 128 output tokens. A document task uses 6,000 input and 256 output tokens. First raise the service context limit to accommodate the largest case only if the measured memory budget supports it. The earlier 2,048-token command intentionally excludes the latter two cases.

Run each class separately, then mix them. Record submission time, first content token time, last token time, actual output length, response status and any queue timeout. Waiting for the first HTTP header is not equivalent to receiving the first visible token. For a stream with n generated tokens, divide the time from first to last token by n − 1 to estimate the average inter-token interval when n exceeds one.

## Interpret a capacity cliff

If throughput increases with concurrent requests and later falls abruptly, check the number of available cache blocks, active sequence count and any preemption or recomputation metrics. A scheduler can spend more time restoring interrupted work than serving new tokens. Compare shorter context reservations and a lower admission limit. Do not silently omit rejected requests from the latency summary. Report attempted requests, completed requests and completion rate.

A common load-test error is to issue the next request only after the prior one completes. This reduces the offered load exactly when the service slows down. For a queue-sensitive application, also replay a fixed arrival schedule and record the waiting time of every submitted request.

## Try it locally

Run vllm serve ./model --host 127.0.0.1 --max-model-len 2048 on supported hardware. Compare one and four concurrent requests using identical output limits.

## What can go wrong

High aggregate throughput can hide poor time to first token. Record both median and tail latency.

## Connections

[KV cache](../../hardware/kv-cache/) · [Benchmark design](../../evaluation/benchmark-design/)

[Further reading online](https://docs.vllm.ai/en/latest/)
