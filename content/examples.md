---
title: Local experiments
---
Use a fresh Linux x86-64 Python 3.11 or 3.12 environment. Download [requirements](../files/examples/requirements.txt), [tiny.py](../files/examples/tiny.py), [train.py](../files/examples/train.py) and [run.py](../files/examples/run.py) into an empty working directory. The scripts also live in the repository under examples.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export HF_HUB_OFFLINE=1
```

Only the first exercise runs without weights. For the others, supply local directories with the full native Transformers or Diffusers checkpoint, tokenizer and processor. Find the [inventory](../catalog/) by repository ID and check its revision. If loading reports a missing configuration, verify your path contains config.json or model_index.json directly. Examples use small inputs for instruction, with no quality guarantee.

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
