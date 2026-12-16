---
title: "llama.cpp"
---
A native inference engine runs supported GGUF architectures across CPU and accelerator backends. Offloading layers trades device memory for less host computation.

## Try it locally

Run llama-cli -m model.gguf -p Hello -n 32 with a small context. Increase GPU layers gradually and record prompt and generation rates from timings.

## What can go wrong

A GGUF container may carry an architecture newer than the binary. Preserve the working build revision and test a cold start.

[Technical reference](https://github.com/ggml-org/llama.cpp)
