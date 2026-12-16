---
title: "Transformers"
---
Auto classes select an implementation from configuration. A tokenizer or processor converts user input to tensor fields consumed by the model.

## Try it locally

Load a local directory with local_files_only=True. Inspect input names, shapes and attention masks. Use eval mode and inference_mode together for a repeatable baseline.

## What can go wrong

A missing implementation may request custom Python. Review code independently and leave trust_remote_code disabled by default.

[Technical reference](https://huggingface.co/docs/transformers/en/index)
