---
title: "Benchmark design"
---
A benchmark defines a dataset, prompt, decoding policy and scorer. Model comparisons become ambiguous when several of these change together.

## Specify the decision before collecting scores

Suppose support staff need a classifier that can run entirely on a workstation. Define a question that can change the deployment decision. Can the smaller checkpoint maintain billing recall above a chosen floor while staying within a peak memory budget? Decide the acceptable error rate with the people using the results. Keep an abstain option for ambiguous cases.

Use one row per case with an ID, input, expected output, slice, provenance and grading rule. Separate examples used to tune prompts from examples reserved for the final comparison. Retain raw completions alongside parsed answers and model settings. Count failures and timeouts in the denominator.

## Work a confusion matrix

A classifier flags 30 of 100 tickets for review. Twenty-four are relevant. Six are false alarms. Another eight relevant tickets were missed. Precision is 24/30 = 80%. Recall is 24/32 = 75%. F1 is twice the product of precision and recall divided by their sum, about 77.4%. Accuracy is 86% because 62 negative cases were correctly ignored.

A higher threshold can save reviewer time while missing more relevant tickets. Compare checkpoints at the same review capacity or the same recall target. Keep counts with percentages. With five examples, a single flip moves a category by twenty percentage points. A small difference at that scale deserves additional cases before release.

## Compare thresholds under a fixed cost model

{{< experiment "confusion" >}}

## Put uncertainty beside the score

An observed fraction is an estimate, especially on a small benchmark. The Wilson interval gives a useful range for a binomial proportion when examples behave approximately like independent trials from a target population. For a nominal 95% interval use a normal critical value near 1.96.

```python
from math import sqrt
def wilson(success, n, z=1.96):
    if not 0 <= success <= n or n == 0:
        raise ValueError("invalid trial count")
    p = success/n
    d = 1 + z*z/n
    center = (p + z*z/(2*n))/d
    radius = z*sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return round(center-radius, 3), round(center+radius, 3)

print(wilson(9, 10), wilson(90, 100))
```

Nine out of ten and ninety out of one hundred both equal 90%. Their intervals are about [0.596, 0.982] and [0.826, 0.945]. The second estimate is tighter. Repeated paraphrases of one original question are correlated. Counting each as a new independent trial will understate uncertainty. When cases are grouped by document or speaker, resample whole groups or report group-level results.

For a comparison on identical questions, inspect the paired wins and losses. Two independent score intervals throw away information about which examples changed. Preserve question IDs and use the [paired regression analysis](../regression-testing/).

## Try it locally

Keep a versioned set of representative prompts and expected properties. Change one variable at a time and publish paired wins, ties and losses.

## What can go wrong

A single average hides regressions on rare tasks. Include per-category sample counts and manually inspect changed answers.

## Connections

[Regression testing](../../evaluation/regression-testing/) · [Reasoning evaluation](../../language/reasoning-evaluation/)

[Further reading online](https://github.com/EleutherAI/lm-evaluation-harness)
