---
title: "Distillation"
---
A student learns from a teacher distribution or a set of generated answers. Temperature softens class probabilities and exposes similarities between alternatives.

## Match the student's output space

When both models score the same vocabulary at aligned positions, divide logits by a temperature T and take softmax. Compute the teacher-weighted sum of log probability ratios, KL(teacher || student). A common objective combines this term multiplied by T² with ordinary labeled cross entropy. Use the same valid target mask for both terms. Keep the teacher frozen and disable its dropout.

Imagine two alternatives scored 4 and 2 by the teacher. At T = 1 the stronger choice gets about 88%. At T = 2 it gets 73%. The weaker alternative now contributes more information about the teacher's uncertainty. Excessive temperature makes the distribution nearly uniform.

## Different tokenizers

For unmatched vocabularies, generate complete answers as text and train the student on its own tokenization. Keep the source prompt, teacher revision, decoding settings, review status and a reason for rejecting any answer. Check numeric answers with deterministic functions where possible. Remove repeated near-identical generations before splitting the data.

Measure three systems on the same unseen questions: the original student, the distilled student and the teacher. If the student gets faster only because replies are shorter, compare quality at matched output budgets. Track agreement with verified answers separately from agreement with the teacher. A small student that copies a recurring teacher mistake has learned the imitation objective without improving that task.

## Try it locally

For matching vocabularies compare softened logits at temperature two and combine divergence with labeled loss. For different tokenizers train on reviewed decoded completions instead.

## What can go wrong

Teacher errors propagate. Keep a human-labeled test split and confirm the teacher terms permit the intended reuse.

## Connections

[Pretraining](../../training/pretraining/) · [Benchmark design](../../evaluation/benchmark-design/)

[Further reading online](https://arxiv.org/abs/1503.02531)
