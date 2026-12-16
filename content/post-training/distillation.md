---
title: "Distillation"
---
A student learns from a teacher distribution or a set of generated answers. Temperature softens class probabilities and exposes similarities between alternatives.

## Try it locally

For matching vocabularies compare softened logits at temperature two and combine divergence with labeled loss. For different tokenizers train on reviewed decoded completions instead.

## What can go wrong

Teacher errors propagate. Keep a human-labeled test split and confirm the teacher terms permit the intended reuse.

[Technical reference](https://arxiv.org/abs/1503.02531)
