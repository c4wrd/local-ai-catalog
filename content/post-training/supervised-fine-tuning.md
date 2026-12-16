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

## Decide which turns teach the model

A multistep support conversation can include an initial clarification, an external lookup and a final resolution. Training on every assistant turn teaches the interaction pattern. Training only on the final answer treats the earlier exchanges as context. Either choice can be defensible, but it produces different denominators and different behavior. Keep a turn identifier for each supervised span so an unexpectedly short or missing segment can be traced back to its source.

For a conversation containing a historical assistant mistake and a later correction, blindly supervising both turns teaches the error as well as the correction. Keep the mistaken text as context if the desired task is error recovery, and apply loss only to the corrected turn. Remove accidental copies of the target from the preceding user message unless the requested operation really is extraction or repetition.

## Verify the shifted objective manually

Here logits have shape batch × sequence × vocabulary. The model has generated one score distribution for each input position. Compare its reported loss to an external reconstruction on the same batch with label smoothing disabled.

```python
import torch.nn.functional as F
def shifted_loss(logits, labels):
    valid = labels[:, 1:] != -100
    if not valid.any():
        raise ValueError("batch contains no targets")
    return F.cross_entropy(logits[:, :-1][valid].float(),
                           labels[:, 1:][valid])
```

A different denominator, label smoothing, auxiliary routing penalty or a model-specific shift can explain a discrepancy. Verify the exact reduction before changing the learning rate. Use the [CPU lab](../../practicals/train-a-decoder/) to inspect a case where only the final two positions are scored.

## Try it locally

Start with 30 reviewed conversations. Render each with the production template. Set prompt labels to -100 and print the decoded supervised tokens. Overfit two examples before a larger run.

## What can go wrong

Truncation can remove every answer token. Reject zero-target rows and verify that the stop token still contributes to loss.

## Connections

[From a base checkpoint to a tested adapter](../../workshop/) · [Sample packing](../../post-training/sample-packing/) · [Gradient accumulation](../../training/gradient-accumulation/)

[Further reading online](https://huggingface.co/docs/trl/en/sft_trainer)
