---
title: Trace a waveform into an audio model
---
A speech recognizer can appear to have forgotten a language when the real problem is that a caller sent stereo data in place of mono or labeled 48 kHz samples as 16 kHz. This lab follows a synthetic tone through storage, framing and frequency analysis. It requires standard Python only. The signal is generated locally and never played aloud.

## Generate a controlled input

Save [audio_lab.py](../../files/examples/audio_lab.py) and run `python3 audio_lab.py`. A one-second sinusoid at 1,000 Hz is sampled 16,000 times. A sine wave repeats once per cycle. Sixteen samples represent each cycle. The script writes a temporary WAV file, reads it back, verifies channel count and sample width and converts signed integers back into floating point.

The run recorded for this edition produced the following output.

```text
complete frames 98
RMS 0.3535 dBFS -9.03
original peak 1000.0 Hz
unfiltered decimation of 6 kHz gives 2000.0 Hz
```

## Identify the representation

PCM records sample values directly. In this example a channel is a sequence of signed 16-bit integers. One second occupies 16,000 × 2 = 32,000 payload bytes before container metadata. Stereo doubles that amount. Stereo PCM often alternates samples from left and right. Flattening those values into a mono sequence doubles the apparent length and mixes positions that were measured at the same instant.

For ordinary stereo speech, averaging the two channels is a possible downmix. If the microphones are out of phase, averaging can partially cancel the voice. Listen to each channel where appropriate, measure levels and compare the downmix before using it in an evaluation. Never assume that a file extension specifies its channel layout.

The script divides signed PCM16 values by 32,768. The minimum integer maps to −1. The maximum maps just below +1. Scaling a second time can reduce normal speech to near silence. Treat integer PCM and already normalized floating point as different input types.

## Understand loudness and clipping

The root mean square of a waveform is the square root of its mean squared samples. A sine wave of peak amplitude 0.5 has RMS 0.5/√2 ≈ 0.35355. Relative to a digital reference amplitude of one, 20 log10(0.35355) is approximately −9.03 dB. This is a simple RMS convention. Perceived loudness also depends on frequency, duration and listening conditions.

A waveform can have a normal average level and badly clipped peaks. Count samples near the limits and inspect long plateaus. If the microphone clipped the signal before storage, reducing the file's amplitude will produce a quieter clipped recording. The [clipping exercise](../../tasks/text-to-audio/) illustrates a check before export.

## Convert time samples to short frames

A 25 ms window at 16 kHz contains 400 samples. Moving the start by 10 ms advances 160 samples. Each complete frame overlaps the previous one by 240 samples. With no padding the number of frames for N samples is floor((N − 400)/160) + 1 when N is at least 400.

For the one-second fixture, starts run from sample zero through sample 15,520. The 98th frame ends just before sample 15,920, leaving 80 unused samples. A processor that centers windows or pads at the boundaries can produce another count. A discrepancy at this stage changes later timestamp conversions. Save the window, hop, padding convention and sample rate alongside a reference feature shape.

## Locate a frequency peak

The script multiplies one frame by a Hann window, lowering the influence of the two endpoints. It then computes a discrete Fourier transform directly. Each frequency bin measures alignment with a sinusoid of a particular frequency. A 400-point transform at 16 kHz has 40 Hz between bins. The 1,000 Hz tone therefore peaks at bin 25. A 1,017 Hz tone lies between bins and distributes energy across neighboring frequencies.

Production code uses a fast Fourier transform rather than the nested sums in this small teaching implementation. A speech frontend often squares magnitudes to estimate power, combines bins with a bank of overlapping frequency bands spaced on a mel scale, applies a logarithm with a floor and normalizes the result. Preserving just the number of mel bands is insufficient. Frequency limits, logarithm convention, window, normalization and trimming rules all affect the numerical values.

## Why skipping samples creates a false tone

The sampling theorem requires a rate above twice the highest frequency being preserved under ideal assumptions. At 16 kHz, a 6 kHz tone fits below the 8 kHz Nyquist limit. Taking every other sample produces an 8 kHz stream whose Nyquist limit is 4 kHz. Without a low-pass filter the 6 kHz component folds to 2 kHz. The script measures this incorrect peak directly.

For real resampling, choose a maintained band-limited resampler and record its settings. Merely changing the WAV header changes speed and pitch without changing the samples. Taking every nth sample without filtering changes the frequency content. Neither is a general resampling solution.

## Transfer the checks to speech

Start with a permitted short utterance, five seconds of silence and a file containing a single known phrase separated by pauses. Compare decoded sample count, RMS, clipping fraction, estimated duration, frame count and the final text. A repeated phrase near chunk boundaries suggests overlap handling. A missing initial consonant after voice detection suggests onset delay or too little padding. If the feature array already differs before inference, fix preprocessing before replacing the checkpoint.

## Connections

[Transcription](../../tasks/automatic-speech-recognition/) · [Voice activity detection](../../tasks/voice-activity-detection/) · [Audio enhancement](../../tasks/audio-to-audio/) · [Speech synthesis](../../tasks/text-to-speech/)
