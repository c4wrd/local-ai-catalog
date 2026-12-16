from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, sqlite3, ast

root = Path("public").resolve()
bad = set()


class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, v in attrs:
            if key not in ("href", "src"):
                continue
            url = urlsplit(v)
            if url.scheme:
                assert tag == "a" and url.scheme == "https", v
                continue
            dest = (page.parent / unquote(url.path)).resolve()
            if dest.is_dir():
                dest = dest / "index.html"
            if not dest.is_relative_to(root) or not dest.is_file():
                bad.add((page.name, v))


for page in root.rglob("index.html"):
    Links().feed(page.read_text())
assert not bad, sorted(bad)[:20]
rows = json.loads((root / "files/models.json").read_text())
files = json.loads((root / "files/inventory.json").read_text())
assert len(rows) == len(set(m["id"] for m in rows)) == 5203
assert len(files) == 62
assert len(list(root.glob("tasks/*/index.html"))) == 52
assert len(list(Path("content").glob("*/*.md"))) >= 166
assert sqlite3.connect(root / "files/models.sqlite").execute(
    "select count(*) from models"
).fetchone() == (len(rows),)
for m in rows:
    assert len(m["revision"]) == 40
    if m["id"] in files:
        assert m["bytes"] == sum(f["bytes"] for f in files[m["id"]])
for path in Path("examples").glob("*.py"):
    ast.parse(path.read_text())
print("Links, metadata, file totals, example syntax and coverage OK")
