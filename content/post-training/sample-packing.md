---
title: "Sample packing"
---
Packing fills a context block with several short examples to reduce padding. The attention mask determines whether later examples can read earlier ones.

## Try it locally

Pack two unrelated dialogues separated by end tokens. Compare the second reply loss in isolation and in the packed batch. Use isolated attention regions when independence matters.

## What can go wrong

An end token is learned text and does not enforce an attention boundary. Check the actual backend support for block masks.

[Technical reference](https://huggingface.co/docs/trl/en/sft_trainer)
