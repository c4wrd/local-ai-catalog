---
title: "Multilingual models"
---
Shared vocabularies allocate different numbers of tokens to comparable sentences. This affects throughput and the amount of useful history in each language.

## Measure cost per useful answer

Token fertility is the number of tokens per chosen reference unit. Word boundaries are not uniform across writing systems, so compare translations of identical tasks as well as per-word statistics. Count both prompt and completion. A tokenizer can represent a script via fallback bytes while still spending many positions per character.

Consider two equally successful responses. One uses 60 tokens at 20 tokens per second and another 120 at 24 tokens per second. Their decode times are three and five seconds. The faster token rate delivers the slower answer. Add prompt processing and user-visible latency before choosing a model.

## Build a small language panel

Collect native examples of dates, currency, local place names, customer questions, spelling variants and mixed-language text. Pair each with a rubric for content, register and response language. Include a question where the correct response quotes a foreign phrase verbatim. A language detector alone may mark this correct quote as a failure.

Compare a shared multilingual prompt with one written natively in each language. If accuracy improves only with native instructions, retain localized templates. If numbers drift in both variants, inspect normalized input and token boundaries. Keep separate scores per language as well as the overall average so a high-volume language cannot hide a regression.

## Identify where quality is lost

A multilingual request can fail during text extraction, normalization, retrieval, model generation or display. Trace one short example through the complete application. Save the original Unicode code points, the normalized text, decoded token round-trip and final response. A terminal font missing a glyph can display a box for a perfectly valid character. An upstream unknown-token substitution actually discards information.

```python
import unicodedata as ud
for word in ["café", "cafe\u0301"]:
    print([f"U+{ord(ch):04X}" for ch in word])
    print(ud.normalize("NFC", word))
```

Both examples display similarly but one uses a combining accent. Normalize only where the task permits. For a legal name or code identifier, store the untouched source along with any normalized comparison form. A display that visually reorders right-to-left text is another reason to compare stored characters rather than screenshots.

## Test cross-language retrieval separately

Use parallel questions with the same underlying answer. Search once in a corpus containing the user's language and once where only a different-language passage exists. Record the first relevant rank, then pass the correct passage directly to the generator. Successful answers with supplied evidence and failures in cross-language search point toward the embedding or lexical matching stage. Poor answers with the correct evidence call for a reader or instruction evaluation.

## Try it locally

Prepare parallel questions with native speakers. Compare token counts, answer language, task score and latency per completed question. Include mixed scripts and proper names.

## What can go wrong

Translation artifacts can make a benchmark easier than native prompts. Preserve Unicode originals and review normalization before deduplication.

## Connections

[Translation](../../tasks/translation/) · [Tokenization](../../foundations/tokenization/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
