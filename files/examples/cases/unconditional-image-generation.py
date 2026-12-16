"""Separate repeated seeds from repeated output

Keep a record of seed, initial noise digest and decoded pixel digest. A repeated seed is an experimental design issue. Two different inputs producing identical decoded bytes deserve investigation even when the seed schedule is correct.

The fixture contains one repeated seed and one pair of different noise inputs yielding the same output. Exact hashes are sensitive to every pixel and cannot detect near duplicates. For similar but nonidentical images compare downsampled descriptors and inspect the closest pairs.
"""

runs = [(1, "n1", "a"), (1, "n1", "a"), (2, "n2", "b"), (3, "n3", "b")]
seeds = [x[0] for x in runs]
by_output = {}
for seed, noise, output in runs:
    by_output.setdefault(output, set()).add(noise)
collisions = [out for out, noises in by_output.items() if len(noises) > 1]
print("repeated seeds", len(seeds) - len(set(seeds)), collisions)
assert collisions == ["b"]
