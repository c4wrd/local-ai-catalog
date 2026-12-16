"""Exercise the dependency-free labs with local fixtures."""

from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import hashlib
import math
import contextlib
import io

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from bigram import TRAIN, TEST, fit, distribution, perplexity
from verify import verify

counts = fit(TRAIN)
vocab = sorted({word for row in counts.values() for word in row} | {"<unk>"})
probs = distribution(counts, "river", vocab)
assert math.isclose(sum(probs.values()), 1)
assert probs["runs"] == 0.25
assert round(perplexity(counts, TEST, vocab), 4) == 4.0568
with TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
    root = Path(d)
    entry = {"path": "file", "bytes": 4, "sha256": hashlib.sha256(b"good").hexdigest()}
    record = {"files": [entry]}
    assert verify(record, root) == 1
    file = root / "file"
    file.write_bytes(b"good")
    assert verify(record, root) == 0
    file.write_bytes(b"oops")
    assert verify(record, root) == 1
    entry["sha256"] = None
    assert verify(record, root) == 2
    entry["path"] = "../file"
    try:
        verify(record, root)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid path accepted")
print("Offline labs OK")
from adapter import update, sigmoid, margin

base = (0.0, 0.0)
a, b, loss = update((1, 0), 1, base, [1.0, -1.0], 0.0, rate=0.2)
assert b == 0.1 and a == [1, -1] and math.isclose(loss, math.log(2))
ref = margin((0, 1), base, a, b)
a, b, loss = update((0, 1), -1, base, a, b, rate=0.2, beta=0.5, reference=ref)
assert math.isclose(loss, math.log(2))
assert sigmoid(-margin((0, 1), base, a, b)) > sigmoid(-ref)

import runpy
from search_lab import QUERIES, rank, fuse

assert rank(QUERIES[3][0]) == []
assert rank(QUERIES[3][0], normalize=True) == ["A7"]
assert rank(QUERIES[4][0], normalize=True)[:2] == ["A8", "A1"]
assert fuse([["A1", "A2", "A3"], ["A4", "A5", "A3"]])[0] == "A3"
cases = sorted(Path("examples/cases").glob("*.py"))
assert len(cases) == 52
for case in cases:
    with contextlib.redirect_stdout(io.StringIO()):
        runpy.run_path(str(case), run_name="__main__")
print("52 task exercises and retrieval fixtures OK")

for demo in ("restore_lab", "audio_lab", "denoise_lab"):
    with contextlib.redirect_stdout(io.StringIO()):
        runpy.run_path("examples/" + demo + ".py", run_name="__main__")
print("Offline restore, audio and denoising exercises OK")
