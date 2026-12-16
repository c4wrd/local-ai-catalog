---
title: "Multilingual models"
---
Shared vocabularies allocate different numbers of tokens to comparable sentences. This affects throughput and the amount of useful history in each language.

## Try it locally

Prepare parallel questions with native speakers. Compare token counts, answer language, task score and latency per completed question. Include mixed scripts and proper names.

## What can go wrong

Translation artifacts can make a benchmark easier than native prompts. Preserve Unicode originals and review normalization before deduplication.

[Technical reference](https://huggingface.co/docs/transformers/en/chat_templating)
