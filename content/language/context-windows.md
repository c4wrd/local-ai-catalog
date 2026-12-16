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

## Account for cached and uncached turns

Many chat clients submit the entire transcript on each request. A server may recognize an identical token prefix and reuse its cache. A timestamp or randomly ordered tool schema near the beginning can destroy that match. To check cache reuse, send two prompts with a long common prefix and different final questions. Compare the number of prompt tokens actually evaluated and the time to first token. Repeat after changing only the first sentence. Avoid attributing a warm disk cache to prefix reuse.

A conversation with 3,000 old tokens, 300 new tokens and a 500-token answer occupies 3,800 positions when generation finishes. Even if the 3,000 old positions are reused for speed, they still occupy logical context. A cache hit does not make the context window larger.

## Design a compaction test

Prepare a five-turn exchange introducing a project name, a numeric limit and a later correction to that limit. Compare a full transcript, a sliding window and a compact summary plus the original correction. Ask for both the current limit and the obsolete one. An effective summary separates superseded decisions from active constraints. When an answer needs exact strings, store the source passage or structured field and retrieve it rather than relying exclusively on a generated digest.

When media is present, inspect the sequence length after the processor expands image or audio inputs. A text tokenizer can see only one placeholder while the actual model receives hundreds of positions. Keep the service's submitted-length metric as the final check.

## Try it locally

For an 8192-token deployment reserve 1024 for the reply and 512 for instructions. Count the rendered conversation and trim whole turns until the remaining input fits 6656 tokens.

## What can go wrong

Blind left truncation can remove system messages. Test retrieval at the beginning, middle and end of the intended length.

## Connections

[KV cache](../../hardware/kv-cache/) · [Retrieval augmented generation](../../retrieval/retrieval-augmented-generation/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
