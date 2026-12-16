---
title: "Tokenization"
---
A tokenizer normalizes text and splits it into vocabulary units. Byte pair encoding learns frequent merges. The decoder expects exactly the ID mapping used during training.

## Follow text through the pipeline

A normalizer may lowercase, compose equivalent Unicode sequences or remove accents. A pre-tokenizer decides where merges can happen. A vocabulary maps the resulting units to integers. A final processor can add start, separator or end markers. Each stage affects model input. The same visible text can arrive as different byte sequences when copied from a browser and a terminal.

A toy byte-pair vocabulary starts with individual letters. In the corpus “low low lower”, suppose the learned merge order first joins l and o, then lo and w. The word lower can become [low, e, r]. If a later rule joins e and r, its length falls to two. The tokenizer follows stored merge priorities during inference. Retraining on a single input would change the ID contract.

## Inspect a saved tokenizer

```python
from transformers import AutoTokenizer
tok = AutoTokenizer.from_pretrained("./model", local_files_only=True)
for text in ["blue", " blue", "BLUE", "café", "cafe\u0301"]:
    ids = tok.encode(text, add_special_tokens=False)
    print(repr(text), ids, tok.convert_ids_to_tokens(ids))
    print(repr(tok.decode(ids, clean_up_tokenization_spaces=False)))
```

If two strings collapse to identical IDs, the model cannot distinguish them from those IDs alone. For code, preserve indentation and line endings. For search highlights use a fast tokenizer with offset mappings and check offsets against the original string. Special tokens can have zero-length spans.

## Understand three common vocabulary designs

**Byte-level BPE** starts from byte representations and learns frequently useful adjacent combinations. A complete byte alphabet can encode unfamiliar input using many small pieces. Some individual token byte sequences are incomplete Unicode characters. A streaming client should decode a growing byte buffer rather than independently replacing incomplete characters on every step.

**WordPiece** commonly segments a word by selecting long matching pieces under a continuation convention. In a BERT-style vocabulary, a token beginning with two hash marks is a continuation of a word. Those characters are metadata about segmentation, not literal text to show a reader. An out-of-vocabulary path may produce a single unknown token.

**Unigram tokenization** assigns scores to vocabulary pieces. Several segmentations may spell the same text. A search over positions chooses a high-scoring sequence of pieces. SentencePiece is a toolkit that supports multiple algorithms, including unigram and BPE. A tokenizer.model filename alone does not tell you which algorithm produced it.

## Preserve answer boundaries

Suppose a completion prompt ends with “Answer:” and a target begins with a space followed by “Paris”. The tokenizer might store the space and city in one unit. A second implementation that strips the space and independently encodes the city can present a different learning target. For supervised data compare the IDs from the complete rendered text to the concatenation of separately processed parts. If they differ, derive labels from the full encoding using offsets or a model-specific assistant mask. Check one example containing non-ASCII text, since offsets in bytes and offsets in characters differ.

## Try it locally

Encode a leading space, a tab, accented characters and a code block. Save IDs and decoded text as a regression fixture. Compare token counts across languages before budgeting context.

## What can go wrong

A tokenizer with the same vocabulary size can assign different IDs. Preserve special-token maps and normalization rules.

## Connections

[Context windows](../../language/context-windows/) · [Multilingual models](../../language/multilingual-models/)

[Further reading online](https://huggingface.co/docs/transformers/en/tokenizer_summary)
