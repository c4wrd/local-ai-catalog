---
title: "Tokenization"
---
A tokenizer normalizes text and splits it into vocabulary units. Byte pair encoding learns frequent merges. The decoder expects exactly the ID mapping used during training.

## Try it locally

Encode a leading space, a tab, accented characters and a code block. Save IDs and decoded text as a regression fixture. Compare token counts across languages before budgeting context.

## What can go wrong

A tokenizer with the same vocabulary size can assign different IDs. Preserve special-token maps and normalization rules.

[Technical reference](https://huggingface.co/docs/transformers/en/tokenizer_summary)
