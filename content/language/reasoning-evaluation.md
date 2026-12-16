---
title: "Reasoning evaluation"
---
Extra generated steps consume decode time and context. For a constrained problem, correctness can be assessed through independently computed outcomes.

## Separate solving from formatting

Choose tasks with mechanically verifiable answers, such as applying a discount followed by sales tax. Generate inputs from a fixed seed and compute answers using integer minor units or an explicit rounding rule. Give the model the same rounding convention. Evaluate the final answer with a strict parser and keep malformed answers as failures in the headline score.

A price of 1,250 cents with 20% off becomes 1,000 cents. Adding 8% tax gives 1,080. Accepting any occurrence of “1080” in the answer could count a list of contradictory guesses as correct. Require one numeric field and reject extra candidates.

## Compare compute budgets

| Output cap | Correct out of 40 | Generated tokens | Tokens per success |
| --- | ---: | ---: | ---: |
| 128 | 24 | 3,600 | 150 |
| 512 | 30 | 12,000 | 400 |

These illustrative runs gain six solutions at a cost of 8,400 additional tokens, or 1,400 per additional success. Whether that is worthwhile depends on the cost of failure. Record truncation separately and rerun only the truncated cases at a higher limit as a diagnostic. Do not substitute that selective rerun for a fresh paired comparison on the full set.

## Use a verifier that cannot reward lucky formatting

The following scorer accepts just one JSON object with the expected integer amount in cents. Python treats booleans as a subclass of integers, so compare the exact type. Reject duplicate keys to avoid accepting an ambiguous object whose last field silently overrides the first.

```python
import json
def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj

def grade(reply, expected):
    try:
        value = json.loads(reply, object_pairs_hook=unique)
    except ValueError:
        return "invalid JSON"
    if type(value) is not dict or set(value) != {"cents"}:
        return "invalid schema"
    if type(value["cents"]) is not int:
        return "wrong type"
    return "correct" if value["cents"] == expected else "wrong amount"

print(grade('{"cents":1080}', 1080))
print(grade('{"cents":1000,"cents":1080}', 1080))
```

Before collecting responses, run the scorer on intentionally bad examples. Include prose surrounding correct JSON, repeated keys, an integer encoded as a string and a plausible wrong total. Some applications permit a normalization layer. If you add one, report the repair rate and score the original output separately. Otherwise a more permissive parser can masquerade as a better reasoning model.

## Explore sampling controls

{{< experiment "sample" >}}

## Try it locally

Generate arithmetic questions with known answers. Compare exact final results at 128 and 512 output tokens. Count truncated replies and measure total generated tokens per correct answer.

## What can go wrong

Long answers can repeat an error confidently. Keep grading independent of writing style and separate formatting failures.

## Connections

[Benchmark design](../../evaluation/benchmark-design/) · [Policy optimization](../../post-training/policy-optimization/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_templating)
