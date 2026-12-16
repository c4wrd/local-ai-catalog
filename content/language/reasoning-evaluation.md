---
title: "Reasoning evaluation"
---
Extra generated steps consume decode time and context. For a constrained problem, correctness can be assessed through independently computed outcomes.

## Try it locally

Generate arithmetic questions with known answers. Compare exact final results at 128 and 512 output tokens. Count truncated replies and measure total generated tokens per correct answer.

## What can go wrong

Long answers can repeat an error confidently. Keep grading independent of writing style and separate formatting failures.

[Technical reference](https://huggingface.co/docs/transformers/en/chat_templating)
