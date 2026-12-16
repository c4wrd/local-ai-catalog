---
title: "Context windows"
---
Weights hold long-term parameters while a running sequence carries temporary state. The context budget includes system text, tool schemas, history, retrieved material and generated tokens.

## Try it locally

For an 8192-token deployment reserve 1024 for the reply and 512 for instructions. Count the rendered conversation and trim whole turns until the remaining input fits 6656 tokens.

## What can go wrong

Blind left truncation can remove system messages. Test retrieval at the beginning, middle and end of the intended length.

[Technical reference](https://huggingface.co/docs/transformers/en/chat_templating)
