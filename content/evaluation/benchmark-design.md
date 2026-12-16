---
title: "Benchmark design"
---
A benchmark defines a dataset, prompt, decoding policy and scorer. Model comparisons become ambiguous when several of these change together.

## Try it locally

Keep a versioned set of representative prompts and expected properties. Change one variable at a time and publish paired wins, ties and losses.

## What can go wrong

A single average hides regressions on rare tasks. Include per-category sample counts and manually inspect changed answers.

[Technical reference](https://github.com/EleutherAI/lm-evaluation-harness)
