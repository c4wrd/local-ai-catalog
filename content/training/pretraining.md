---
title: "Pretraining"
---
Causal language modeling predicts the next token from earlier ones. The objective averages negative log probability over valid target tokens. Repeated updates learn both local structure and longer dependencies.

## Trace the training signal

Take a sequence [start, red, boat, end]. At start the target is red. At red the target is boat. At boat the target is end. The final position has no next token in this sequence. A causal mask allows all three predictions to run in parallel without leaking future words.

If the three correct-token probabilities are 0.5, 0.25 and 0.125, their negative natural logs are about 0.693, 1.386 and 2.079. Mean loss is 1.386 nats. Perplexity is exp(1.386), about 4. It is the inverse geometric mean probability of the correct token. Compare perplexities only on identical tokenization, data and masking.

## Follow the tiny decoder experiment

Read [the complete CPU implementation](../../files/examples/tiny.py). The embedding table maps characters to vectors. A learned position table distinguishes identical characters at different offsets. The triangular mask blocks later positions. The linear head emits one logit per character. Transposing the output places classes in the dimension expected by cross entropy.

1. Record the uniform reference, then the loss before the twentieth update.
2. Replace the repeated text with two unrelated passages. Build the vocabulary once. Split before making windows.
3. Keep training windows random, but score all held-out targets consistently. Do not compare changing random validation batches as if they were identical.
4. Save the lowest validation-loss model. If training loss falls while validation rises, inspect duplication, model size and training duration.

Estimate wall time by dividing the planned number of processed tokens by measured training tokens per second. Add checkpoint and evaluation time. Record distinct corpus tokens separately from repeated exposures.

## Choose a learning-rate schedule in token units

An optimizer updates weights from gradients. Its learning rate sets the step scale. Warmup starts below the planned peak and ramps up during early training, when gradient statistics are still settling. A later decay reduces update size as the run approaches its budget. Define the schedule in terms of successful optimizer steps or consumed tokens. Changing world size or accumulation can break the equivalence between the two.

For a run with 100 million input tokens, a five-million-token warmup and 25,000 tokens per update, the peak occurs after 200 updates. If you double tokens per update and retain 200 warmup updates, the model now sees ten million warmup tokens. When reproducing a run, preserve the original schedule units and record how padding was counted.

A cosine decay after warmup can be expressed as a fraction of the peak. This example reaches a floor of 10% by the end. It is a teaching schedule, not a universal optimizer setting.

```python
from math import cos, pi

def fraction(seen, warm=5_000_000, total=100_000_000):
    if not 0 < warm < total or seen < 0:
        raise ValueError("invalid token schedule")
    if seen < warm:
        return seen / warm
    phase = min(1, (seen-warm)/(total-warm))
    return 0.1 + 0.9 * (1 + cos(pi*phase)) / 2

print([fraction(n) for n in [0, 2500000, 5000000, 100000000]])
```

## Check for a trivial solution

A structured corpus can teach punctuation, separators and fixed phrases long before the answer-bearing tokens. Report a loss for all positions and a separate metric for the content you care about. In the [recorded CPU runs](../../practicals/train-a-decoder/), one run consistently emitted an end marker yet always chose the same destination. Overall likelihood alone would have hidden the cause.

## Try it locally

Train the tiny transformer example. Compare validation loss with the natural logarithm of vocabulary size, the loss from uniform guesses. Repeat with shuffled characters.

## What can go wrong

Libraries often shift targets internally. Shifting twice teaches a two-token jump. Verify one batch by printing aligned inputs and targets.

## Connections

[Dataset preparation](../../training/dataset-preparation/) · [Checkpoint recovery](../../training/checkpoint-recovery/) · [Local experiments](../../examples/)

[Further reading online](https://huggingface.co/docs/transformers/en/tasks/language_modeling)
