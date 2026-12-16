---
title: "Supervised fine-tuning"
---
SFT teaches the conditional distribution of desired replies. In assistant-only training, prompt tokens participate in attention but their labels are ignored by the loss.

## Try it locally

Start with 30 reviewed conversations. Render each with the production template. Set prompt labels to -100 and print the decoded supervised tokens. Overfit two examples before a larger run.

## What can go wrong

Truncation can remove every answer token. Reject zero-target rows and verify that the stop token still contributes to loss.

[Technical reference](https://huggingface.co/docs/trl/en/sft_trainer)
