---
title: Understand diffusion with a two-value experiment
---
A generative image pipeline is hard to debug when text conditioning, a random seed, a scheduler and a decoder all change together. We can isolate one piece of the problem by replacing a large neural network with an exact probability calculation. The clean data in this exercise contains just two possible values, −1 and +1. You can work through the math with a calculator or run [denoise_lab.py](../../files/examples/denoise_lab.py) using standard Python.

## Start with a known signal and add noise

Let x be a clean example and ε be a draw from a standard normal distribution with mean zero and variance one. Choose a signal retention a strictly between zero and one. Construct a noisy observation y.

```text
y = √a × x + √(1 − a) × ε
```

The square roots control variance. With equally likely −1 and +1, the original signal has variance one. Independent noise has variance one too. Combining them with these coefficients keeps the overall variance at one. At a = 0.95 the signal coefficient is about 0.975. At a = 0.05 it is about 0.224. The latter observation is mostly noise.

In a common diffusion training formulation, a corresponds to the cumulative signal retention at a particular timestep. Sampling a timestep and generating y directly avoids simulating every preceding noising step during training. A neural model is told the timestep so it can interpret the noise level. Different model families use different schedules and objectives.

## Infer which clean value produced the observation

For a fixed x, the observation has a Gaussian distribution with mean √a × x and variance 1 − a. To compare the two candidates, compute a log score proportional to the negative squared distance from each mean. The common normalization cancels. Equal prior probabilities mean neither answer receives a starting advantage.

```text
score(x) = −(y − √a × x)² / (2 × (1 − a))
P(positive) = exp(score(+1)) / (exp(score(+1)) + exp(score(−1)))
```

For a = 0.5 and y = 0.5, the positive candidate has score about −0.043 and the negative candidate about −1.457. The probability of +1 is about 0.804. For squared error, the best estimate is the conditional mean, 2 × 0.804 − 1 ≈ 0.608. If the task instead asks for the most likely class, select +1. The two objectives produce different answers.

At y = 0 both signs are equally likely. The conditional mean is zero, a value absent from the clean training distribution. This is an important distinction between minimizing average reconstruction error and drawing a plausible sample. A generative process needs a way to resolve uncertainty.

## Recover a noise prediction

Solve the forward equation for noise using the estimated clean value. The program converts the estimate to a predicted noise and reconstructs the clean estimate from it. The round-trip assertion checks the algebra.

```text
predicted noise = (y − √a × estimated clean) / √(1 − a)
estimated clean = (y − √(1 − a) × predicted noise) / √a
```

A neural denoiser may instead predict a clean sample, a velocity parameterization or a flow field. A scheduler expecting one kind of output can produce a distorted image from a model trained for another. Check the configured prediction type and scaling before increasing denoising steps.

## Run the observed experiment

The example uses seed eight and 2,000 paired draws. The same clean examples and noise values are reused across the retention levels. Only the signal-to-noise ratio changes.

| Retention | Mean squared error, rounded | Incorrect sign choices |
| ---: | ---: | ---: |
| 0.95 | 0.0000 | 0 / 2,000 |
| 0.50 | 0.4005 | 277 / 2,000 |
| 0.05 | 0.9253 | 763 / 2,000 |

The first value is rounded and no finite sample proves zero future errors. Try changing the positive prior to 0.8. To do this consistently, change the clean sample distribution and add log(0.8) and log(0.2) to their corresponding candidate scores. Under heavy noise the majority class will exert more influence.

## Relate the exercise to an image pipeline

1. **Encode conditioning.** A text encoder produces features from tokenized prompts. Some pipelines need two encoders or an image representation. Preserve both the tokenizer and any pooled conditioning features expected by the denoiser.
2. **Initialize a latent.** Text-to-image generation typically starts from noise. An edit pipeline can encode a source image and apply a selected amount of noise. Save the latent or generator state if you need paired comparisons.
3. **Iterate.** The scheduler chooses noise levels and the numerical update rule. The model estimates the appropriate quantity from the current state and conditions. A common classifier-free guidance formula adds a multiple of the conditional-minus-unconditional prediction to the unconditional prediction. A scale of one then reproduces the conditional prediction in that convention.
4. **Decode.** A latent pipeline converts the final representation to pixels with a separate decoder. A pixel-space diffusion system can operate directly on image samples. The two-value experiment above covers the inference of a clean value, not a complete learned reverse sampler.

If a fixed image prompt produces an unexpected result, record model revision, encoder output shape, image dimensions, seed, scheduler, prediction type, step count, guidance, precision and decoder. Change only one input between comparisons. A seed alone cannot reproduce a draw across every implementation or device.

## Connections

[Image generation](../../tasks/text-to-image/) · [Image editing](../../tasks/image-text-to-image/) · [Unconditional generation](../../tasks/unconditional-image-generation/) · [Component storage](../storage-plan/)
