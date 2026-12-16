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

## Try it locally

Trace a batch of two sequences of length 16 through a width-64 block. The input and output both have shape (2,16,64). Replace the last token and compare earlier logits in evaluation mode.

## What can go wrong

Earlier logits should remain stable in a causal model. A change suggests leakage through the attention mask or active dropout.

## Connections

[Attention](../../foundations/attention/) · [Architecture selection](../../training/architecture-selection/) · [Pretraining](../../training/pretraining/)

[Further reading online](https://arxiv.org/abs/1706.03762)
