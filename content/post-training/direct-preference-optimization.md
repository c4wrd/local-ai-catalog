---
title: "Direct preference optimization"
---
DPO compares chosen and rejected completion log probabilities relative to a reference. It pushes the policy toward a larger relative margin using a logistic objective.

## Compute one pair by hand

Let the preferred answer have summed log probability −8 under the policy and −10 under the reference. The rejected answer has −7 and −8 respectively. The current margin is −1. The reference margin was −2. The improvement is +1 even though the rejected answer still has higher raw probability. DPO rewards the **change in relative odds**.

```python
from math import exp, log1p
def dpo(chosen, rejected, base_chosen, base_rejected, beta):
    z = beta * ((chosen-rejected) - (base_chosen-base_rejected))
    return max(0, -z) + log1p(exp(-abs(z)))
print(round(dpo(-8,-7,-10,-8,0.1), 4))  # 0.6444
```

The numerically stable expression avoids overflowing an exponential for large negative margins. Increasing beta changes both gradient scale and how quickly the sigmoid saturates. Compare validation preference accuracy, actual sampled responses and deviation from the reference when changing it.

## Verify a training run

Render the prompt once and branch into the two replies. Mask the shared prefix. Include the end marker consistently. Sum token log probabilities over each completion, using the identical token boundaries for policy and reference. A length-normalized average implements a different objective.

The [example trainer](../../files/examples/train.py) disables an initially neutral adapter for its reference pass. After supervised tuning, disabling the adapter would recover the original base. If the reference should represent the supervised model, freeze a separate copy of that supervised state or cache its pair scores. Invalidate caches when the template, truncation, checkpoint or data changes.

## Vary the reference and policy

{{< experiment "preference" >}}

The displayed slope is the derivative of the loss with respect to the policy margin. For a positive beta and a pair with identical relative odds to the reference, its value is −beta / 2. As the policy strongly favors the chosen response relative to the reference, the magnitude tends toward zero. A mislabeled pair with a large negative change can therefore remain influential even when many correct pairs are already easy.

## Detect a preference shortcut

Record four numbers for every pair before and after training: policy chosen score, policy rejected score and the corresponding frozen reference scores. Also keep completion lengths. Group pairs where the chosen answer is longer, shorter or the same length. If nearly all measured gains occur when the chosen reply is longer, construct a balanced subset with matched facts and different lengths.

Preference accuracy can improve when both answers become less likely but the rejected response falls faster. Generate fresh replies to held-out prompts and score correctness, relevance, brevity and invalid format separately. When the reference is an SFT model, a repeated text-only training corpus or unrelated capability check helps determine whether new preferences came at the cost of previously useful behavior.

## Try it locally

Use two replies to the same prompt. Sum completion log probabilities for each under policy and frozen reference. Subtract reference margin from policy margin and apply negative log sigmoid after scaling by beta.

## What can go wrong

When policy equals reference the loss is about 0.693. Check for prompt mismatches, swapped preferences and accidental reference updates if initialization differs.

## Connections

[Preference datasets](../../post-training/preference-datasets/) · [Supervised fine-tuning](../../post-training/supervised-fine-tuning/) · [Local experiments](../../examples/)

[Further reading online](https://arxiv.org/abs/2305.18290)

[Trace a complete two-answer update](../../workshop/#a-complete-update-with-no-third-party-packages) in standard Python, including a frozen supervised reference and a merged-weight check.
