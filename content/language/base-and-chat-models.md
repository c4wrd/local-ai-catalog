---
title: "Base and chat models"
---
A base model learns continuations. Instruction tuning shifts the distribution toward answers following role markers. The tokenizer often carries the serialization recipe in its chat template.

## Try it locally

Send a user message through apply_chat_template with add_generation_prompt enabled. Inspect the decoded prefix and compare it with a plain completion using the same weights.

## What can go wrong

Adding special tokens twice can cause empty responses. When formatting to text first, disable automatic special tokens during the next encoding step.

[Technical reference](https://huggingface.co/docs/transformers/en/chat_templating)
