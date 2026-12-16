---
title: "Coding models"
---
Code models learn regularities in syntax and repository structure. Some support fill-in-the-middle with separate prefix, suffix and middle markers.

## Construct a reproducible repair problem

Give the model a function signature, its callers and a clearly specified failure. A prefix-only completion cannot see later code. A fill-in-the-middle model can condition on both sides if the runner uses its trained sentinel order. For chat-based repair ask for a patch against a fixed file revision. Check that it applies cleanly before any tests run.

For a small local case, define a function that groups adjacent equal values and returns (value, count) pairs. Supply one positive example and reserve the following assertions for grading.

```python
def check(group):
    assert group([]) == []
    assert group([1]) == [(1,1)]
    assert group([2,2,3,2]) == [(2,2),(3,1),(2,1)]
    assert group([None,None,0]) == [(None,2),(0,1)]
```

The third case distinguishes grouping runs from counting occurrences globally. The fourth exposes bugs that treat a valid value as a missing marker. Record syntax errors, timeouts and incorrect results separately. Keep generated code in an isolated environment with resource limits.

## Interpret attempts

If one of five samples succeeds, the sample hit rate is 20%. A user allowed five attempts with a reliable test oracle may still solve that task. Report the attempt budget and the selection rule. A model whose first answer passes consistently may better suit interactive completion than one whose best result requires extensive sampling.

## Try it locally

Remove a function body from a small package. Offer its signature and callers as context. Run proposed completions in an isolated temporary environment with fixed tests and no credentials.

## What can go wrong

A passing visible test can conceal hard-coded values. Include empty input, boundary values and a withheld case.

## Connections

[Regression testing](../../evaluation/regression-testing/) · [Local agents](../../retrieval/local-agents/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
