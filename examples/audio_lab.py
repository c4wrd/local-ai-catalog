"""Synthetic waveform, spectrum and sample-rate checks. No audio hardware needed."""

from math import sin, cos, pi, sqrt, log10
from cmath import exp
from pathlib import Path
from tempfile import TemporaryDirectory
import struct
import wave


def tone(freq, rate, n):
    return [0.5 * sin(2 * pi * freq * i / rate) for i in range(n)]


def rms(samples):
    return sqrt(sum(s * s for s in samples) / len(samples))


def peak(samples, rate):
    n = len(samples)
    # Hann window with a zero at either end.
    windowed = [
        s * 0.5 * (1 - cos(2 * pi * i / (n - 1))) for i, s in enumerate(samples)
    ]

    def magnitude(k):
        return abs(sum(x * exp(-2j * pi * k * i / n) for i, x in enumerate(windowed)))

    k = max(range(n // 2 + 1), key=magnitude)
    return k * rate / n


def demo():
    rate = 16000
    signal = tone(1000, rate, rate)
    with TemporaryDirectory() as temp:
        path = Path(temp) / "tone.wav"
        with wave.open(str(path), "wb") as f:
            f.setparams((1, 2, rate, 0, "NONE", "not compressed"))
            f.writeframes(struct.pack("<16000h", *(round(v * 32767) for v in signal)))
        with wave.open(str(path), "rb") as f:
            assert (f.getnchannels(), f.getsampwidth(), f.getframerate()) == (
                1,
                2,
                rate,
            )
            raw = f.readframes(f.getnframes())
        samples = [i[0] / 32768 for i in struct.iter_unpack("<h", raw)]
    starts = list(range(0, len(samples) - 400 + 1, 160))
    print("complete frames", len(starts))
    print("RMS", round(rms(samples), 4), "dBFS", round(20 * log10(rms(samples)), 2))
    frequency = peak(samples[:400], rate)
    high = tone(6000, rate, 400)
    aliased = peak(high[::2], rate // 2)
    print("original peak", frequency, "Hz")
    print("unfiltered decimation of 6 kHz gives", aliased, "Hz")
    assert len(starts) == 98 and frequency == 1000 and aliased == 2000


if __name__ == "__main__":
    demo()
