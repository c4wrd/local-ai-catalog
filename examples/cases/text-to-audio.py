"""Detect clipping before listening tests

Inspect a normalized waveform before conversion to signed PCM. Count samples above the representable range and inspect the peak. Scaling down before export can prevent new clipping, but it cannot recover dynamics already flattened inside a model.

Two samples exceed unit magnitude. Linear scaling to a 0.95 peak preserves the ratio of all nonzero values. This is a sample-peak check. Inter-sample peaks and perceived loudness need separate measurement when mastering an actual clip.
"""

wave = [0.0, 0.6, 1.2, 0.4, -1.1, -0.3]
peak = max(map(abs, wave))
over = sum(abs(v) > 1 for v in wave)
gain = min(1, 0.95 / peak) if peak else 1
output = [v * gain for v in wave]
print(peak, over, round(max(map(abs, output)), 2))
assert over == 2 and max(map(abs, output)) <= 1
