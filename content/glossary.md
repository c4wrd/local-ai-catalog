---
title: Glossary and reading map
---
The terms below follow a request from raw text to a deployed model. Use the section links to locate calculations, code and diagnostics.

## Representing data

**Token, ID and vocabulary** — A token is a unit processed by a model. The vocabulary assigns integer IDs. A piece of a word, whitespace or a control marker can occupy a token. A tokenizer converts between text and these IDs. [Inspect token boundaries](../foundations/tokenization/).

**Tensor, shape and dtype** — A tensor is a numerical array. Its shape gives the length of each axis. A shape of (2, 16, 64) has 2,048 elements. A dtype specifies how values are represented. At two bytes per value, the payload takes 4,096 bytes.

**Parameter, activation and gradient** — A parameter is a stored coefficient of the network. An activation is an intermediate computed for an input. A gradient is the derivative of a loss with respect to a quantity, such as a parameter. Training can store all three simultaneously.

**Embedding and pooling** — An embedding is a learned vector. Pooling combines a sequence or grid into fewer vectors. Masked mean pooling sums valid vectors and divides by the number of valid positions. [Work through pooling](../foundations/embeddings/).

**Logit and softmax** — Logits are unconstrained scores. Softmax exponentiates and normalizes them to sum to one. Adding the same constant to every logit changes no probabilities. Independent binary decisions often use a sigmoid on each score instead.

## Training and adaptation

**Epoch, batch, microbatch and update** — An epoch is a pass through a dataset. A batch contributes to one update. A microbatch is the portion processed at once. Accumulating gradients lets several microbatches contribute before the optimizer changes parameters. [Check the weighting](../training/gradient-accumulation/).

**Loss, optimizer and schedule** — A loss quantifies discrepancy from the training objective. An optimizer uses gradients and possibly saved statistics to update parameters. A learning-rate schedule changes step size as training progresses.

**Checkpoint, adapter and merge** — A checkpoint saves model state at a point in training. An adapter stores a smaller change relative to a parent. A merge folds compatible changes into the parent's weights. Resuming training can also require optimizer, random and data-loader state.

**SFT, LoRA and QLoRA** — Supervised fine-tuning learns from desired outputs. Low-rank adaptation limits which parameters are trained. Quantized LoRA uses a compressed frozen base. The objective and the parameterization are independent choices. [Choose an adaptation method](../post-training/).

**DPO and PPO** — Direct preference optimization learns from paired completions relative to a reference. Proximal policy optimization updates a policy from sampled actions and rewards using a clipped surrogate objective. They require different data and monitoring.

## Serving

**Prefill, decode and latency** — Prefill processes the input. Decode adds output tokens. Time to first token also includes queueing and setup. Total latency includes the remaining decoding and delivery. Throughput measures work completed per time interval across one or many users.

**KV cache and context** — Attention can reuse keys and values computed for earlier tokens. Context is the sequence available for the current prediction. The cache is runtime memory and normally disappears after a request. [Estimate memory](../hardware/kv-cache/).

**Temperature, top-k and top-p** — Positive temperature divides logits before sampling. Lower values concentrate probability. Top-k keeps a fixed number of candidates. Top-p keeps the smallest descending prefix whose cumulative mass reaches a threshold. For greedy output, turn sampling off.

**Weight format and quantization** — Safetensors stores named tensor data. GGUF can also include tokenizer and architecture metadata. Quantization approximates numerical values using fewer bits. A file format by itself does not specify the numerical precision or runtime support.

## Retrieval and evaluation

**Bi-encoder, cross-encoder and RAG** — A bi-encoder produces independent representations suitable for indexing. A cross-encoder scores a pair jointly. Retrieval-augmented generation places selected evidence into a generation request. [Follow a query](../retrieval/retrieval-augmented-generation/).

**Precision, recall and F1** — Precision divides correct positive predictions by all positive predictions. Recall divides them by all actual positives. F1 is their harmonic mean. State how empty denominators are handled. [See a worked confusion matrix](../evaluation/benchmark-design/).

**IoU and suppression** — Intersection over union divides shared area by the area covered by either region. Non-maximum suppression typically retains a high-scoring box and removes strongly overlapping lower-scoring boxes. [Inspect duplicate detections](../tasks/object-detection/).

**Latent, denoiser and scheduler** — A latent is an internal representation, often smaller than decoded media. A denoiser predicts information used to update a noisy state. The scheduler determines noise levels and the update rule. [Follow image generation](../tasks/text-to-image/).

## Preserving files

**Revision, shard and digest** — A revision identifies a repository tree. A shard is one piece of a larger checkpoint. A digest summarizes exact bytes. A matching SHA-256 digest establishes equality to the reference with high confidence, provided that reference is trusted. [Verify a selection](../preservation/integrity-checks/).

**GB and GiB** — One GB is 1,000,000,000 bytes. One GiB is 1,073,741,824. A 10 GB file occupies about 9.31 GiB before any loading overhead.
