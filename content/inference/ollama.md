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

## Read a streaming response correctly

The native generate endpoint can return newline-delimited JSON. Each completed line is a separate object. A network read is allowed to contain part of a line or several lines. Iterate over complete lines and handle a final status record, which may carry counters even if it contains no additional text.

```python
import json
from urllib.request import Request, urlopen
req = Request("http://127.0.0.1:11434/api/generate",
              data=json.dumps({"model":"desk", "prompt":"Name a tree.",
                               "stream":True}).encode(),
              headers={"Content-Type":"application/json"})
complete = False
with urlopen(req, timeout=120) as response:
    for line in response:
        part = json.loads(line)
        if part.get("error"):
            raise RuntimeError(part["error"])
        print(part.get("response",""), end="", flush=True)
        if part.get("done"):
            complete = True
            break
if not complete:
    raise RuntimeError("stream ended without a final record")
```

The chat endpoint places text in a nested message object. An OpenAI-compatible endpoint can use server-sent events instead. Choose the parser for the endpoint actually called.

## Recreate a service after moving machines

Preserve the tested model input, Modelfile, service version and launch environment. An effective Modelfile can refer to an internal blob path that only exists on the original host. Replace that reference in a portable copy with the original verified local file and run the creation command on the target machine. Compare a cold first request, a warm request and the same request after unloading the model.

## Try it locally

Write a Modelfile containing FROM ./model.gguf and PARAMETER num_ctx 2048 on separate lines. Run ollama create desk -f Modelfile and ollama run desk.

## What can go wrong

A friendly tag can change. Save the source file hash and effective template before reproducing the service elsewhere.

## Connections

[GGUF](../../inference/gguf/) · [Base and chat models](../../language/base-and-chat-models/)

[Further reading online](https://docs.ollama.com/modelfile)
