---
title: "Preference datasets"
---
A pair expresses a relative judgment conditional on a prompt. A useful dataset separates correctness, style and brevity and records what the reviewer valued.

## Try it locally

Write a rubric before collecting answers. Blind the model identities, randomize display order and collect a second judgment on a subset. Preserve ties separately.

## What can go wrong

If longer answers always win, a policy can increase verbosity without improving correctness. Examine win rates by length difference.

[Technical reference](https://arxiv.org/abs/2305.18290)
