---
title: "llama.cpp"
---
A native inference engine runs supported GGUF architectures across CPU and accelerator backends. Offloading layers trades device memory for less host computation.

## Establish a CPU reference

Start with a trusted llama.cpp build that includes llama-cli and llama-server. Keep the build information with your model. A completion checkpoint is convenient for isolating tokenizer and loading problems because it does not need chat formatting.

```bash
llama-cli --version
llama-cli -m ./model.gguf -ngl 0 -c 2048 -n 24 --temp 0 -p "The capital of Italy is"
llama-server -m ./model.gguf -ngl 0 -c 2048 --host 127.0.0.1 --port 8080
```

Use another terminal to check readiness and submit a completion. Wait for model initialization before interpreting an unavailable status as a load failure.

```bash
curl -fsS http://127.0.0.1:8080/health
curl -fsS http://127.0.0.1:8080/completion -H 'Content-Type: application/json' \
  -d '{"prompt":"The capital of Italy is","n_predict":24,"temperature":0}'
```

Inspect the response content and timing fields. A simple prompt tests transport and decoding, not factual reliability. Stop the server with Ctrl-C. For chat models use the corresponding messages endpoint and confirm template detection in the startup log.

## Tune one constraint at a time

Increase offloaded layers only on a build with the appropriate accelerator backend. Record how many layers actually moved. Increase context separately. If memory jumps before the first prompt, inspect preallocated cache and scratch buffers. If the first request alone is slow, compare warm requests before changing quantization.

## Try it locally

Run llama-cli -m model.gguf -p Hello -n 32 with a small context. Increase GPU layers gradually and record prompt and generation rates from timings.

## What can go wrong

A GGUF container may carry an architecture newer than the binary. Preserve the working build revision and test a cold start.

## Connections

[GGUF](../../inference/gguf/) · [CPU inference](../../hardware/cpu-inference/)

[Further reading online](https://github.com/ggml-org/llama.cpp)
