---
title: "Model families"
---
Compare checkpoints by architecture, tokenizer lineage and tuning stage. Two derivatives with similar names can require different prompt formats and runtimes.

## Try it locally

Build a small matrix with GPT-2 for completion, Qwen for chat and Mistral for base adaptation. Use the same underlying question but render it with each native format. Save both inputs.

## What can go wrong

Parameter count alone misses vocabulary overhead, context cost and sparse routing. Record measured latency and task accuracy alongside size.

[Technical reference](https://huggingface.co/docs/transformers/en/chat_templating)
