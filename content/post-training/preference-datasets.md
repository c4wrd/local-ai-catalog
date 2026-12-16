---
title: "Preference datasets"
---
A pair expresses a relative judgment conditional on a prompt. A useful dataset separates correctness, style and brevity and records what the reviewer valued.

## Annotate a concrete pair

Prompt: “The museum opens at noon. Reply with the time only.” Candidate A says “12:00 PM”. Candidate B says “The museum opens at noon every day.” Both express the time, but B adds an unsupported recurrence and violates the format. Record these reasons separately. If the goal is to isolate verbosity, rewrite B without the unsupported claim.

Store a stable prompt ID, shared context, two unmodified replies, randomized display order, reviewer decision, rubric version and reason codes. Keep the raw A/B judgment before transforming it into chosen and rejected text. A join error that reverses order can train the opposite preference.

## Detect shortcuts

Suppose reviewers choose the longer answer in 90 of 100 pairs. Examine pairs where both answers are correct and measure the preference again. Then inspect cases where only the shorter answer is correct. If verbosity wins even there, refine the rubric and re-annotate a small batch before continuing.

Have two reviewers independently grade a shared sample. If 16 of 20 decisions agree, report 80% raw agreement and the four disagreement types. This small set is a diagnostic, not a reliability guarantee. Preserve ties and both-bad judgments outside the strict pairwise training set. Split by prompt family before generating variants to prevent near-identical comparisons appearing in evaluation.

## Preserve the randomized order

A review tool may show system A on the left for one prompt and on the right for the next. Save both candidate IDs, their displayed order and the selected position. Convert to a chosen/rejected pair only after joining the exact version of the prompt shown to the reviewer.

```python
def orient(left, right, decision):
    if left == right:
        raise ValueError("identical candidates")
    if decision == "left":
        return left, right
    if decision == "right":
        return right, left
    if decision in {"tie", "both_bad"}:
        return None
    raise ValueError("unknown review decision")

assert orient("r2", "r1", "right") == ("r1", "r2")
```

## Check positional bias

Place a small repeated batch in a second review round with its display order reversed. Match outcomes by candidate identity. A reviewer who selects the same side on most repeated pairs while changing the chosen content may be reacting to presentation. A genuine tie forced into a binary answer can create the same pattern. Give reviewers a way to mark uncertainty.

Report pair count after excluding ties, counts by language and task, answer-length differences and disagreement rate. If disagreements cluster around ambiguous requests, revise the rubric or keep those prompts in a separate ambiguity set. Do not turn an unresolved conflict into two opposing training rows by accident.

## Try it locally

Write a rubric before collecting answers. Blind the model identities, randomize display order and collect a second judgment on a subset. Preserve ties separately.

## What can go wrong

If longer answers always win, a policy can increase verbosity without improving correctness. Examine win rates by length difference.

## Connections

[Direct preference optimization](../../post-training/direct-preference-optimization/) · [Benchmark design](../../evaluation/benchmark-design/)

[Further reading online](https://arxiv.org/abs/2305.18290)
