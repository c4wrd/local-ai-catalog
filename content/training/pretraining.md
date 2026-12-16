---
title: "Pretraining"
---
Causal language modeling predicts the next token from earlier ones. The objective averages negative log probability over valid target tokens. Repeated updates learn both local structure and longer dependencies.

## Try it locally

Train the tiny transformer example. Compare validation loss with the natural logarithm of vocabulary size, the loss from uniform guesses. Repeat with shuffled characters.

## What can go wrong

Libraries often shift targets internally. Shifting twice teaches a two-token jump. Verify one batch by printing aligned inputs and targets.

[Technical reference](https://huggingface.co/docs/transformers/en/tasks/language_modeling)
