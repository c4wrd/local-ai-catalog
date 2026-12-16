---
title: "Context windows"
---
Weights hold long-term parameters while a running sequence carries temporary state. The context budget includes system text, tool schemas, history, retrieved material and generated tokens.

## Build a budget from the rendered input

The trained context length, runtime limit and useful retrieval length can all differ. Use the smallest verified limit. Count after applying the template. Tool definitions, image placeholders expanded by a processor, source citations and separators compete with conversation history. Some engines reserve memory for the full configured length even on short requests.

Suppose a model serves 8,192 tokens. Allocate 1,024 to output, 512 to policy and 640 to schemas. The current request costs 416 and recent conversation 2,000. This leaves 3,600 tokens. Six passages of 560 tokens plus a 40-token header each fit exactly. A seventh passage needs another 600. Drop redundant evidence before shortening the question.

## Measure effective reach

Create a document with a unique invented key, for example “The willow code is 7914”. Surround it with unrelated prose and ask for the code. Move the sentence from the first tenth to the middle and then the last tenth. Repeat with fresh codes and a missing-key control. Plot exact answer rate against actual encoded length.

Failures only near the middle suggest position sensitivity. Failures only at the beginning often indicate truncation. A plausible code in the missing-key condition indicates a weak abstention rule. Keep the pre-truncation and submitted token counts so these causes remain distinguishable. Increasing a runtime flag alone does not establish that positional extrapolation works.

## Try it locally

For an 8192-token deployment reserve 1024 for the reply and 512 for instructions. Count the rendered conversation and trim whole turns until the remaining input fits 6656 tokens.

## What can go wrong

Blind left truncation can remove system messages. Test retrieval at the beginning, middle and end of the intended length.

## Connections

[KV cache](../../hardware/kv-cache/) · [Retrieval augmented generation](../../retrieval/retrieval-augmented-generation/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
