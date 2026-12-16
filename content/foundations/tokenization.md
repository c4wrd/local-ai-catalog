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

## Try it locally

Encode a leading space, a tab, accented characters and a code block. Save IDs and decoded text as a regression fixture. Compare token counts across languages before budgeting context.

## What can go wrong

A tokenizer with the same vocabulary size can assign different IDs. Preserve special-token maps and normalization rules.

## Connections

[Context windows](../../language/context-windows/) · [Multilingual models](../../language/multilingual-models/)

[Further reading online](https://huggingface.co/docs/transformers/en/tokenizer_summary)
