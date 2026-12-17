---
title: Local experiments
---
Start with [100 language model examples](../language/model-examples/) for model-specific requests, expected answers and local runtime instructions.

Use a fresh Linux x86-64 Python 3.11 or 3.12 environment. Download [requirements](../files/examples/requirements.txt), [tiny.py](../files/examples/tiny.py), [train.py](../files/examples/train.py) and [run.py](../files/examples/run.py) into an empty working directory. The scripts also live in the repository under examples.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export HF_HUB_OFFLINE=1
```

Of the numbered exercises, only the first runs without pretrained weights. For a package-free alternative see the [first offline lab](../start/). For the others, supply local directories with the full native Transformers or Diffusers checkpoint, tokenizer and processor. Find the [inventory](../catalog/) by repository ID and check its revision. If loading reports a missing configuration, verify your path contains config.json or model_index.json directly. Examples use small inputs for instruction, with no quality guarantee.

## 1 · Train a decoder

Run `python tiny.py` on CPU. Watch cross entropy fall and read the continuation. The repeated validation pattern tests learning mechanics only. Replace the text with two distinct passages to test generalization.

## 2–5 · Supervision, adapters and preferences

Set BASE to a local HuggingFaceTB/SmolLM2-135M directory. Allow several GB of RAM for full tuning. Run each exercise in a fresh directory to preserve earlier results.

```bash
export BASE=/models/smollm
python train.py sft "$BASE"
python train.py lora "$BASE"
python train.py dpo "$BASE"
# Only with compatible NVIDIA CUDA and torch build
pip install bitsandbytes==0.46.1
python train.py qlora "$BASE"
```

SFT saves full weights. LoRA updates query and value projections. DPO uses the disabled adapter as a frozen reference and should start near 0.693. QLoRA stores the base in NF4. Check the output directory for adapter_config.json after adapter runs. If no modules match, inspect the base architecture. A single update demonstrates gradient flow. Hold out real evaluation examples before training for production.

## 6–9 · Chat, API, evaluation and quantization

Use Qwen/Qwen2.5-0.5B-Instruct in CHAT. Allow 8 GB host memory for the CPU exercises. Compare the last two commands in separate processes to measure the effect of dynamic quantization on exact answers, time and memory. An unsupported quantized kernel calls for a compatible x86 torch build.

```bash
export CHAT=/models/qwen
python run.py chat "$CHAT"
python run.py api "$CHAT"
# From another terminal, then stop the server with Ctrl-C
curl http://127.0.0.1:8088/v1/chat/completions -H 'Content-Type: application/json' -d '{"messages":[{"role":"user","content":"Hello"}]}'
python run.py eval "$CHAT"
python run.py quant "$CHAT"
```

Expect a short explanation, then a JSON choices array from the server. The loopback demonstration implements the non-streaming messages subset only. Keep it private.

## 10 · Retrieval

Point ENCODER at sentence-transformers/all-MiniLM-L6-v2. Run `ENCODER=/models/minilm python run.py rag "$CHAT"`. Inspect the retrieved sentence before checking the answer for noon. Try changing the museum opening time and verify the reply follows.

## 11 · Image synthesis

With google/ddpm-cat-256 run `python run.py image /models/cat`. Look for sample.png. Twenty denoising steps favor a quick CPU demonstration. Increase the step count if the sample is noisy.

## 12 · Speech recognition

Record a short sentence in voice.wav, mono 16 kHz signed PCM16. Run `python run.py speech /models/whisper` with openai/whisper-tiny. Check the returned text against your sentence. A failed audio assertion indicates the recording format needs conversion.

## 13 · Visual question answering

Run `python run.py vision /models/smolvlm` with HuggingFaceTB/SmolVLM-256M-Instruct. The script draws a red square in memory and asks its color. Change the fill and check if the reply changes. If the processor rejects images, check for the matching processor configuration.

## Start without external packages

The [count-based model](../start/) trains and evaluates from five sentences in a standalone Python file. It is a useful first exercise when the full ML stack is unavailable. For storage exercises, the [file verifier](../preservation/integrity-checks/) also uses only Python's standard library.

## Which results have been checked?

The count model and tiny neural decoder ran on CPU. A randomly initialized miniature local checkpoint exercised the SFT, LoRA, DPO, chat, API, evaluation, CPU quantization and retrieval code paths. This verifies execution mechanics only. The toy checkpoint does not answer real questions. QLoRA and the image, audio and vision exercises require separate validation with their intended runtimes and assets.

Keep a new directory for each run. Record the command, Python version, checkpoint revision, output directory and actual response. To repeat a run on a disconnected machine, first [preserve the dependency bundle](../preservation/dependency-preservation/). If an example fails, locate the [first unsuccessful stage](../troubleshooting/) before changing versions.

For a second standard-library exercise, [calculate a supervised update and three DPO steps](../workshop/#a-complete-update-with-no-third-party-packages). The script includes a numerical assertion that checks the merged projection.

## Longer projects and task-specific exercises

- [Train a causal decoder on a CPU](../practicals/train-a-decoder/) from generated examples, adapt two projections and verify a merged checkpoint. Compare five recorded runs before changing the seed.
- [Build a document retriever](../practicals/retrieval-lab/) with the standard library. See how to handle a query with no shared words and an exception that outranks a general policy.
- [Choose a small exercise for any of the 52 task categories](../exercises/). Each one tests a distinct operation without requiring any pretrained model.
