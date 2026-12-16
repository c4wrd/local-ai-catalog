---
title: "GGUF"
---
GGUF packages named tensors and metadata such as tokenizer settings. Different tensors in a single file may use different quantization types.

## Try it locally

Inspect the loader summary for architecture, tensor types and context. For split files collect every numbered part and open the first shard with a compatible loader.

## What can go wrong

A similarly named projector may be required for images. A successful text response does not verify multimodal support.

[Technical reference](https://github.com/ggml-org/llama.cpp)
