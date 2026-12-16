"""Verify one selected model directory against an Atlas acquisition export."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath


def verify(record, root):
    files = record.get("files")
    if not files:
        raise ValueError("No files selected or inventory unavailable")
    root = root.resolve(strict=True)
    errors = unchecked = checked = 0
    seen = set()
    for entry in files:
        name = entry["path"]
        rel = PurePosixPath(name)
        if (
            not name
            or rel.is_absolute()
            or ".." in rel.parts
            or "\\" in name
            or ":" in name
            or str(rel) != name
            or name in seen
            or name == "."
        ):
            raise ValueError(f"Invalid or duplicate path {name!r}")
        seen.add(name)
        file = (root / name).resolve()
        if not file.is_relative_to(root):
            raise ValueError(f"File outside archive {name!r}")
        if not file.is_file():
            print("MISSING", repr(name))
            errors += 1
        elif entry["bytes"] is not None and file.stat().st_size != entry["bytes"]:
            print("SIZE MISMATCH", repr(name))
            errors += 1
        elif entry.get("sha256"):
            with file.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            if digest != entry["sha256"]:
                print("HASH MISMATCH", repr(name))
                errors += 1
            else:
                checked += 1
        else:
            print("NO UPSTREAM DIGEST", repr(name))
            unchecked += 1
    print(f"{checked} verified, {unchecked} without digest, {errors} failures")
    return 1 if errors else 2 if unchecked else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("repository")
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    records = json.loads(args.manifest.read_text(encoding="utf8"))["models"]
    matches = [r for r in records if r["id"] == args.repository]
    if len(matches) != 1:
        parser.error("Choose one repository ID present exactly once in the export")
    print(matches[0]["id"], matches[0]["revision"])
    raise SystemExit(verify(matches[0], args.directory))
