---
title: "Model families"
---
Compare checkpoints by architecture, tokenizer lineage and tuning stage. Two derivatives with similar names can require different prompt formats and runtimes.

## Read a family tree

A family can include a base, one or more instruction runs, specialist derivatives, adapters and precision conversions. Each edge changes a different part of the system. A tokenizer change alters the input representation. A training run changes weights. Quantization changes their numerical representation. An adapter stores a difference that must be applied to a particular parent.

| Need | First candidate from this edition | Important boundary |
| --- | --- | --- |
| Study next-token learning | SmolLM2-135M | Small base, limited capacity |
| Test a local chat template | Qwen2.5-0.5B-Instruct | Check answer quality on the target language |
| Compare code patches | Qwen2.5-Coder-7B-Instruct | Larger memory budget and isolated test runner |
| Study a historical decoder | GPT-2 | Completion interface, no native chat expectation |

## Compare without confounding variables

First match the task and normalize output length and grading. Next compare two precision variants from the **same revision** under the same backend. Finally compare backends using equivalent weights. If architecture, template and runtime all change together, an observed difference cannot be assigned to quantization.

Store the publisher, exact repository and revision, architecture class, parent revision if documented, format and template digest. A matching family name does not guarantee interchangeable adapters. Layer names, dimensions, vocabulary IDs and weight lineage all matter.

## Try it locally

Build a small matrix with GPT-2 for completion, Qwen for chat and Mistral for base adaptation. Use the same underlying question but render it with each native format. Save both inputs.

## What can go wrong

Parameter count alone misses vocabulary overhead, context cost and sparse routing. Record measured latency and task accuracy alongside size.

## Connections

[Architecture selection](../../training/architecture-selection/) · [Repository snapshots](../../preservation/repository-snapshots/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
