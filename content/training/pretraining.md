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

## Try it locally

Train the tiny transformer example. Compare validation loss with the natural logarithm of vocabulary size, the loss from uniform guesses. Repeat with shuffled characters.

## What can go wrong

Libraries often shift targets internally. Shifting twice teaches a two-token jump. Verify one batch by printing aligned inputs and targets.

## Connections

[Dataset preparation](../../training/dataset-preparation/) · [Checkpoint recovery](../../training/checkpoint-recovery/) · [Local experiments](../../examples/)

[Further reading online](https://huggingface.co/docs/transformers/en/tasks/language_modeling)
