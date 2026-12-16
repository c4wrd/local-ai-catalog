---
title: Start with a language model you can inspect
---
A language model estimates what could come next. To see the entire process from training data to a measured result, build a small model that stores counts in memory. You can do this exercise with pencil and paper or with the included [bigram.py](../files/examples/bigram.py) and Python 3.11+. It needs no packages, external data, GPU or downloaded weights.

## 1 · Define a prediction

In this exercise a token is a whitespace-separated word. A **bigram** is a pair of consecutive tokens. A bigram model looks back exactly one token. When given “the river” it uses “river” and forgets “the”. Add a start marker to learn how sentences begin and an end marker to learn when to stop.

| Training sentence | Number of occurrences |
| --- | ---: |
| the river runs | 2 |
| the river flows | 1 |
| the road bends | 1 |
| the road ends | 1 |

The repeated sentence carries twice the weight. This is a miniature version of what happens when a web corpus contains many copies of the same article.

## 2 · Fit the model

Walk through the first sentence and increment four counters. They represent start → the, the → river, river → runs and runs → end. Repeat for each sentence. After “the” the counts are three for river and two for road. After “river” there are two for runs and one for flows.

Dividing by the row total gives a maximum-likelihood estimate. After river, runs has probability 2/3. The unseen continuation bends has probability zero. A single zero makes the probability of a whole sentence zero, even if the other words are familiar.

**Add-one smoothing** reserves probability for unseen outcomes. Include the seven observed words, an end marker and an unknown-word marker in the prediction vocabulary. The start marker can never be an output. Add one to each count and nine to each row total.

| Candidate after river | Observed | Smoothed probability |
| --- | ---: | ---: |
| runs | 2 | 3/12 = 0.25 |
| flows | 1 | 2/12 ≈ 0.167 |
| each of seven other outcomes | 0 | 1/12 ≈ 0.083 |

The row sums to one. With only three observed transitions, smoothing dominates. This helps explain why a sample can sound odd even though the top prediction is reasonable.

## 3 · Generate and score

Save the linked script and run it from its directory.

```bash
python3 bigram.py
```

The supplied data gives uniform perplexity **9** and model perplexity **4.0568**. Four generated lines follow. The code uses a seeded random generator. The first generated line can be “the flows” because sampling can choose a lower-probability word. Greedy generation would always choose the largest score. The eight-step cap prevents a sequence from running indefinitely.

For a manual check, the probability of “the river flows” including the last stop is (6/14) × (4/14) × (2/12) × (2/10). Multiply by the analogous probability for “the road bends” and take the inverse eighth root, because the two examples contain eight predicted transitions. The script adds logarithms to avoid numerical underflow.

Both scoring sentences also occur in training. This is a deliberate arithmetic check. It does **not** measure generalization.

## 4 · Change one assumption

Replace TEST with ["the river bends", "the road runs"]. Both sentences are made of familiar words but use unseen transitions. Predict which probabilities will fall, then run the script. Next remove the duplicate training sentence and inspect the probabilities after river. Finally change alpha from 1 to 0.1 in the function definition. Seen transitions will gain probability at the expense of unseen ones.

## 5 · Move to a neural model

A count table has a separate row for each history. Extending it to a long context produces too many possible histories. A neural model instead learns representations and shared functions that predict from many positions. Start with [tokenization](../foundations/tokenization/), [embeddings](../foundations/embeddings/) and [attention](../foundations/attention/). Then run [the tiny transformer](../examples/) and trace its [loss calculation](../training/pretraining/).

For an existing local model, read [how to assemble its files](../preservation/repository-snapshots/) before choosing a [runtime](../inference/). If you already have a working model, use the [support classifier workshop](../workshop/) to measure what an adapter changes.
