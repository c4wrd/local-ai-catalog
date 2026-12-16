---
title: "Supervised fine-tuning"
---
SFT teaches the conditional distribution of desired replies. In assistant-only training, prompt tokens participate in attention but their labels are ignored by the loss.

## Build labels you can inspect

For an assistant-only example the model needs the entire conversation as input. Only the desired answer and its termination marker contribute direct loss. In many causal language model implementations the loss compares logits at t with labels at t+1. The following miniature sequence shows unshifted labels passed to such a model.

| Position | Input | Label | Why |
| --- | --- | --- | --- |
| 0 | user marker | −100 | Context |
| 1 | question | −100 | Context |
| 2 | assistant marker | −100 | Context |
| 3 | Four | ID of Four | First answer token |
| 4 | end | ID of end | Learn to stop |

The logit at position 2 predicts “Four”. The logit at 3 predicts the end marker. Ignoring prompt labels still allows the prompt to influence gradients through attention.

## Prevent subtle boundary errors

A tokenizer can merge a trailing space with the first answer word. Encoding prompt and answer separately may differ from tokenizing the joined string. Prefer a chat template with generation spans and a verified assistant mask, or obtain offsets on the full rendered text. Decode supervised IDs and inspect actual boundaries including punctuation, newlines and end tokens. The small standalone trainer intentionally uses separately encoded segments for its simple synthetic task.

## Choose a stopping point

Start by fitting two examples and verify that greedy decoding reproduces them. Expand to a grouped validation split. Compare exact answer correctness, output format, early termination and a small set of unrelated capabilities against the base. Keep the earliest checkpoint that meets the desired tradeoff. A lower token loss can simply reflect learning a frequent boilerplate prefix.

## Try it locally

Start with 30 reviewed conversations. Render each with the production template. Set prompt labels to -100 and print the decoded supervised tokens. Overfit two examples before a larger run.

## What can go wrong

Truncation can remove every answer token. Reject zero-target rows and verify that the stop token still contributes to loss.

## Connections

[From a base checkpoint to a tested adapter](../../workshop/) · [Sample packing](../../post-training/sample-packing/) · [Gradient accumulation](../../training/gradient-accumulation/)

[Further reading online](https://huggingface.co/docs/trl/en/sft_trainer)
