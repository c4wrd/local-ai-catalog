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

## Try it locally

Run vllm serve ./model --host 127.0.0.1 --max-model-len 2048 on supported hardware. Compare one and four concurrent requests using identical output limits.

## What can go wrong

High aggregate throughput can hide poor time to first token. Record both median and tail latency.

## Connections

[KV cache](../../hardware/kv-cache/) · [Benchmark design](../../evaluation/benchmark-design/)

[Further reading online](https://docs.vllm.ai/en/latest/)
