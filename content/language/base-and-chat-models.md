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

## Try it locally

Send a user message through apply_chat_template with add_generation_prompt enabled. Inspect the decoded prefix and compare it with a plain completion using the same weights.

## What can go wrong

Adding special tokens twice can cause empty responses. When formatting to text first, disable automatic special tokens during the next encoding step.

## Connections

[Tokenization](../../foundations/tokenization/) · [Supervised fine-tuning](../../post-training/supervised-fine-tuning/) · [Text Generation](../../tasks/text-generation/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
