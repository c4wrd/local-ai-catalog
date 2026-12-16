---
title: "Base and chat models"
---
A base model learns continuations. Instruction tuning shifts the distribution toward answers following role markers. The tokenizer often carries the serialization recipe in its chat template.

## Decide what counts as a valid input

A completion checkpoint learns likely continuations of text. A useful prompt might contain two complete key-value examples followed by a third key. An instruction checkpoint has seen messages serialized into a particular sequence of delimiters. It can learn to end a turn when a dedicated marker appears. Base and instruction versions of the same family may share most weights yet need different prompts.

For a completion model try “France → Paris, Italy → Rome, Japan →”. For chat, supply one user message asking for Japan's capital and request the city alone. Compare the extracted city, number of tokens and termination reason. If the model generates both sides of a conversation, inspect the final turn marker and configured end IDs.

## Save a prompt fixture

```python
from transformers import AutoTokenizer
t = AutoTokenizer.from_pretrained("./chat", local_files_only=True)
messages = [{"role":"user","content":"Reply with the capital of Japan only."}]
print(repr(t.apply_chat_template(messages, tokenize=False,
                                add_generation_prompt=True)))
ids = t.apply_chat_template(messages, add_generation_prompt=True)
print(ids, t.eos_token_id)
```

A missing template is a configuration question. Check the exact checkpoint before borrowing a template from a relative. Some models require a single combined user turn, others accept a separate system role. Preserve successful rendered strings alongside the structured input. When switching runtimes compare the full prefix and stop conditions before touching temperature.

## Debug the turn boundary

A chat client has two separate jobs. It must render prior turns in a format seen during training and tell the generation engine where a new response ends. Rendering can insert tokens that never appear in any user's message. An end-of-turn ID can differ from the generic end-of-text ID. If a model finishes a good answer and then invents another user, capture the raw token stream before stripping special tokens and locate the first boundary marker.

Try the same two exchanges against a fresh process and a long-lived service. For the first exchange ask the model to remember a fictional color. In the second, ask for the color using the complete message history. Now remove the history and repeat. The second answer is grounded only in the first case. A model file does not itself maintain your chat session between stateless requests.

## Choose a baseline for adaptation

If the task requires structured replies and reliable role following, start from a compatible instruction checkpoint and measure its existing performance before training. When the main goal is to study next-token prediction on a new collection, compare a base checkpoint on that collection's likelihood. A base model can score well on text continuation while performing poorly in a chat evaluation. Keep both scorecards when your workflow includes continued pretraining followed by instruction tuning.

For a proposed template change, store the old and new rendered strings, token counts, last ten prefix IDs and first end ID. These four artifacts usually narrow a compatibility failure faster than comparing paragraphs of generated text.

## Try it locally

Send a user message through apply_chat_template with add_generation_prompt enabled. Inspect the decoded prefix and compare it with a plain completion using the same weights.

## What can go wrong

Adding special tokens twice can cause empty responses. When formatting to text first, disable automatic special tokens during the next encoding step.

## Connections

[Tokenization](../../foundations/tokenization/) · [Supervised fine-tuning](../../post-training/supervised-fine-tuning/) · [Text Generation](../../tasks/text-generation/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
