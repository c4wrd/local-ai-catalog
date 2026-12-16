---
title: "Ollama"
---
A local service associates a model name with layers, templates and defaults. A Modelfile can import a supported local GGUF.

## Build a reproducible local model

Start the Ollama service once. Desktop installations may already run it. In a directory with a compatible local checkpoint, save this text as Modelfile. Use a model with embedded template metadata for the first chat test.

```text
FROM ./model.gguf
PARAMETER num_ctx 2048
PARAMETER temperature 0
PARAMETER num_predict 64
```

```bash
ollama create desk -f Modelfile
ollama show desk --modelfile
curl -fsS http://127.0.0.1:11434/api/chat -H 'Content-Type: application/json' \
  -d '{"model":"desk","stream":false,"messages":[{"role":"user","content":"Name one planet."}]}'
```

Read message.content in the returned object. Disabling streaming yields one JSON document. A streaming response instead contains successive JSON records that a client must accumulate. Save the effective settings and response alongside the tested runner version.

## Interpret timings

If eval_count is 40 and eval_duration is two billion nanoseconds, throughput is 20 generated tokens per second. Divide prompt_eval_count by prompt_eval_duration separately using the same unit conversion. A long load_duration reflects cold start. Run a second request while the model is resident before judging the decoder. Use ollama ps to inspect currently resident models and ollama stop desk to release the model when finished.

## Try it locally

Write a Modelfile containing FROM ./model.gguf and PARAMETER num_ctx 2048 on separate lines. Run ollama create desk -f Modelfile and ollama run desk.

## What can go wrong

A friendly tag can change. Save the source file hash and effective template before reproducing the service elsewhere.

## Connections

[GGUF](../../inference/gguf/) · [Base and chat models](../../language/base-and-chat-models/)

[Further reading online](https://docs.ollama.com/modelfile)
