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

## Separate repository context from model capability

For a repair task, start from a failing test on a known project revision. Collect the implementation, its public contract and a small set of representative call sites. Exclude generated files, unrelated dependencies and the expected patch. Use the same context order for every model under comparison. If the code uses an internal helper, supply its signature or a short implementation. Guessing how that helper works is a different task from repairing the target function.

Run three conditions. Give the model only the function, then the function with callers, and finally an intentionally irrelevant file of the same length. An improvement with callers but not filler suggests the added evidence matters. A decline with both long inputs suggests context management or truncation. Track how much of the proposed patch is outside the expected area.

## Count outcomes without cherry-picking

Suppose five independent completions include two test-passing solutions. The probability that a uniformly chosen pair contains at least one success is one minus the chance of drawing two failures without replacement. With three failures among five candidates, that is 1 − (3/5 × 2/4) = 0.7. This finite-sample pass-at-two estimator assumes a test can identify a success among the proposed candidates. It does not guarantee that a user reading two patches will choose the correct one. Report the count of attempts, sampling settings, selection rule and test coverage alongside the rate.

## Try it locally

Remove a function body from a small package. Offer its signature and callers as context. Run proposed completions in an isolated temporary environment with fixed tests and no credentials.

## What can go wrong

A passing visible test can conceal hard-coded values. Include empty input, boundary values and a withheld case.

## Connections

[Regression testing](../../evaluation/regression-testing/) · [Local agents](../../retrieval/local-agents/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
