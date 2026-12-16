---
title: "Ollama"
---
A local service associates a model name with layers, templates and defaults. A Modelfile can import a supported local GGUF.

## Try it locally

Write a Modelfile containing FROM ./model.gguf and PARAMETER num_ctx 2048 on separate lines. Run ollama create desk -f Modelfile and ollama run desk.

## What can go wrong

A friendly tag can change. Save the source file hash and effective template before reproducing the service elsewhere.

[Technical reference](https://docs.ollama.com/modelfile)
