"""Practice a model restore in an isolated, disposable directory (Python 3.11+)."""

from hashlib import sha256
import json
from pathlib import Path
from shutil import copytree, copyfile
from tempfile import TemporaryDirectory

from verify import verify


def run_model(path):
    vocab = json.loads((path / "vocab.json").read_text())
    # An intentionally tiny bigram model. Row i holds one next-token count per ID.
    counts = json.loads((path / "state/counts.json").read_text())
    i = vocab.index("river")
    return vocab[max(range(len(vocab)), key=lambda j: counts[i][j])]


def rehearsal(root):
    source = root / "reference"
    (source / "state").mkdir(parents=True)
    (source / "vocab.json").write_text(json.dumps(["river", "flows", "runs"]))
    counts = [[0, 1, 2], [0, 0, 0], [0, 0, 0]]
    (source / "state/counts.json").write_text(json.dumps(counts))
    manifest = {"files": []}
    for p in sorted(source.rglob("*.json")):
        manifest["files"].append(
            {
                "path": p.relative_to(source).as_posix(),
                "bytes": p.stat().st_size,
                "sha256": sha256(p.read_bytes()).hexdigest(),
            }
        )

    restored = root / "restored"
    copytree(source, restored)
    assert verify(manifest, restored) == 0
    assert run_model(restored) == "runs"

    # Only the temporary copy changes. An equal-size edit changes the prediction.
    path = restored / "state/counts.json"
    counts[0] = [0, 2, 1]
    path.write_text(json.dumps(counts))
    assert path.stat().st_size == (source / "state/counts.json").stat().st_size
    assert verify(manifest, restored) == 1
    copyfile(source / "state/counts.json", path)
    assert verify(manifest, restored) == 0

    # A manifest can match every listed byte yet omit an essential component.
    partial = root / "partial"
    (partial / "state").mkdir(parents=True)
    copyfile(path, partial / "state/counts.json")
    incomplete = {
        "files": [f for f in manifest["files"] if f["path"].startswith("state/")]
    }
    assert verify(incomplete, partial) == 0
    try:
        run_model(partial)
    except FileNotFoundError:
        print("Expected failure: vocabulary absent from the partial selection")
    else:
        raise AssertionError("incomplete model loaded")
    assert verify(manifest, partial) == 1
    copyfile(source / "vocab.json", partial / "vocab.json")
    assert verify(manifest, partial) == 0
    print("Recovered continuation:", run_model(partial))
    assert run_model(partial) == "runs"


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        rehearsal(Path(temp))
