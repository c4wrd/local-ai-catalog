---
title: "Transformers"
---
A block mixes information across positions with attention and processes each position with a feed-forward network. Residual paths add each update to the incoming state, allowing many layers to refine a shared representation.

## Trace one forward pass

Start with a batch of token IDs. A lookup creates one vector per position. Position information may enter through an added vector or a rotation of attention queries and keys. Within each block, attention moves information between positions. The feed-forward sublayer expands each vector into a wider space, applies a nonlinearity and projects it back. The same weights act on every position.

A common pre-normalized decoder block can be read as two updates. Normalization keeps activation scales manageable. The residual addition leaves a direct path for both information and gradients.

```text
a = x + attention(normalize1(x), causal_mask)
y = a + feed_forward(normalize2(a))
```

After the last block, a language head maps each vector to one score per vocabulary item. With width 64 and 8,000 vocabulary entries, the projection needs 512,000 weights, potentially shared with the input table. During generation the last valid position supplies the distribution for the next token. During training many positions provide targets in parallel.

## Choose the information flow

| Design | What a position can read | Useful output |
| --- | --- | --- |
| Encoder | All unmasked input positions | Contextual features or span scores |
| Causal decoder | Earlier positions and itself | Next-token distribution |
| Encoder–decoder | Full source through cross-attention, preceding output through causal attention | A new target sequence |

A bidirectional encoder can use the right half of a sentence to resolve a missing word. Giving a next-token predictor the same visibility during training would expose the answer. A tiny training loss coupled with incoherent generation warrants checking target alignment and masking first.

## Understand position in a model with no recurrence

The attention score for two identical content vectors is insensitive to their spacing unless the model supplies position information. A learned absolute position table assigns a vector to each index. The training run only updates entries it actually uses. Extending this table by appending random rows leaves later positions untrained.

Rotary position embeddings instead rotate pairs of query and key coordinates by angles determined by position and frequency. With a shared rotation rule, the dot product between rotated vectors depends on the difference between their angles. This gives relative separation a role in attention without explicitly storing a different learned table entry for every position. Changing the frequency schedule changes the model's behavior. Preserve the checkpoint's scaling configuration.

## Recognize the main tensor names

A checkpoint may name query, key and value projections separately or concatenate them along one axis. When reviewing a conversion, compare the operator shapes before splitting a fused projection. For width 4,096 with 32 query heads and eight KV heads of width 128, the query has 4,096 outputs while each key and value has 1,024. A fused projection has 6,144 outputs. Dividing it into three equal parts would silently assign the wrong features.

A pre-normalized block applies normalization before the sublayer. A post-normalized block normalizes the residual sum. LayerNorm subtracts the feature mean and divides by a measure of spread. RMSNorm scales by the root mean square without subtracting that mean. These operations can share compatible weight shapes while computing different functions. A successful tensor import is only the first test. Compare output logits on several short prefixes with the original implementation.

## Try it locally

Trace a batch of two sequences of length 16 through a width-64 block. The input and output both have shape (2,16,64). Replace the last token and compare earlier logits in evaluation mode.

## What can go wrong

Earlier logits should remain stable in a causal model. A change suggests leakage through the attention mask or active dropout.

## Connections

[Attention](../../foundations/attention/) · [Architecture selection](../../training/architecture-selection/) · [Pretraining](../../training/pretraining/)

[Further reading online](https://arxiv.org/abs/1706.03762)
