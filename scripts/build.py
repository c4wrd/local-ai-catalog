from pathlib import Path
from bundles import estimate, bundles, profiles
from reference import artifact_reference, task_reference, labs
import json, gzip, hashlib, csv, sqlite3, shutil, re

root = Path("snapshots/2026-12-16")
out = Path("static/files")
out.mkdir(exist_ok=True)
for folder in ("tasks", "models"):
    Path("content", folder).mkdir(exist_ok=True)
manifest = json.loads((root / "manifest.json").read_text())


def read(key):
    b = (root / (key + ".gz")).read_bytes()
    assert hashlib.sha256(b).hexdigest() == manifest[key]["sha256"]
    return json.loads(gzip.decompress(b))


for k in manifest:
    read(k)
tags = read("tags")
tasks = {t["id"]: t for t in tags["pipeline_tag"]}
descriptions = read("tasks")
assert set(descriptions) <= tasks.keys()
notes = {
    k: (a, b)
    for k, a, b in (
        l.split("|") for l in Path("scripts/tasks.txt").read_text().splitlines()
    )
}
assert tasks.keys() == notes.keys() == labs.keys()


def save(name, obj):
    (out / name).write_text(json.dumps(obj, ensure_ascii=False))


save("taxonomy.json", tags)
save("tasks.json", tasks)
shutil.copy(root / "manifest.json", out)
for pattern in ("*.py", "requirements.txt", "probes.json", "cases/*.py", "runs/seed-*.json"):
    for src in Path("examples").glob(pattern):
        dest = out / src
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
rows = {}
files = {}


def add(m, t, rank=None):
    id = m["id"]
    ts = m.get("tags", [])
    license = next((s[8:] for s in ts if s.startswith("license:")), "unknown")
    fmt = ", ".join(
        s
        for s in ts
        if s in "gguf safetensors pytorch onnx mlx transformers.js tf jax".split()
    )
    q = re.search(
        r"(?i)(?:^|[-_/])(awq|gptq|fp8|int8|int4|nf4|4bit|8bit|exl2|q[2-8]_[a-z0-9_]+)",
        id,
    )
    r = rows.setdefault(
        id,
        dict(
            id=id,
            revision=m["sha"],
            tasks={},
            library=m.get("library_name") or "unknown",
            license=license,
            access="gated" if m.get("gated") else "public",
            downloads=m["downloads"],
            likes=m["likes"],
            created=m.get("createdAt", "")[:10],
            parameters=(m.get("safetensors") or {}).get("total"),
            family=(m.get("config") or {}).get("model_type")
            or id.split("/")[-1].split("-")[0].lower(),
            format=fmt or "unknown",
            quant=q[1].upper() if q else "unspecified",
            priority="Sample",
            bytes=None,
        ),
    )
    r["tasks"].setdefault(t, rank)
    return r


def detail(m, t, p, note, leader=True):
    r = add(m, t)
    assert r["revision"] == m["sha"]
    id = r["id"]
    fs = [
        dict(
            path=x["rfilename"],
            bytes=x.get("size"),
            sha256=x.get("lfs", {}).get("sha256"),
        )
        for x in m["siblings"]
    ]
    files[id] = fs
    r["bytes"] = (
        sum(x["bytes"] for x in fs) if all(x["bytes"] != None for x in fs) else None
    )
    if r["license"] in ("unknown", "other") or r["access"] == "gated":
        p = "Review"
    slug = "record-" + str(len(files))
    r.update(priority=p, slug=slug, note=note)
    url = f"https://huggingface.co/{id}/tree/{m['sha']}"
    Path("content/models", slug + ".md").write_text(f"""---
title: "{id}"
priority: {p}
task: {t}
---
**{p}** · {r["library"]} · {r["license"]} · {r["access"]}

{note}

{estimate(id, fs)}
{artifact_reference(m, fs, t, leader)}
## Test for a compatible pipeline

{notes[t][1]}

Use the [task guide](../../tasks/{t}/) and compare alternatives in the [catalog](../../catalog/?task={t}). Confirm the architecture is supported in the named library before acquisition. The inventory covers **all** repository files, including alternate formats. It may exclude external dependencies.

## Preservation

[Inspect pinned repository]({url}) · [Plan files](../../catalog/?model={id})

Revision `{m["sha"]}` · {len(fs)} files · {r["bytes"]} bytes. Check the license text and any base or processor dependency before archiving.
""")


priority = {
    "openai-community/gpt2": "P3",
    "google-bert/bert-base-uncased": "P3",
    "sentence-transformers/all-MiniLM-L6-v2": "P0",
    "BAAI/bge-small-en-v1.5": "P1",
    "openai/clip-vit-base-patch32": "P1",
    "google/vit-base-patch16-224": "P1",
    "facebook/bart-large-cnn": "P1",
    "cross-encoder/ms-marco-MiniLM-L6-v2": "P1",
}
for t, x in tasks.items():
    ms = read(t)
    assert len(ms) == 100 and all(m.get("pipeline_tag") == t for m in ms)
    for i, m in enumerate(ms):
        add(m, t, i + 1)
    m = read("pick-" + t)
    id = m["id"]
    assert id == ms[0]["id"]
    detail(
        m,
        t,
        priority.get(id, "Review"),
        (
            "Useful compact or historical baseline for this task. "
            if id in priority
            else "Download leader, pending review. The Hub label may describe a derivative or a different use. "
        )
        + notes[t][0],
    )
    a, b = notes[t]
    libraries = (
        ", ".join(descriptions.get(t, {}).get("libraries") or [])
        or "Check the model card for a supported runtime."
    )
    papers = [
        tag[6:] for tag in m.get("tags", []) if re.fullmatch(r"arxiv:[0-9.]+", tag)
    ]
    references = " · ".join(
        f"[{ref}](https://arxiv.org/abs/{ref})" for ref in papers[:4]
    )
    Path("content/tasks", t + ".md").write_text(f"""---
title: "{x["label"]}"
group: {x["subType"]}
---
{a}

## Evaluation exercise

{b}

{task_reference(t, tasks, ms)}
## Implementation references

Hub task libraries · {libraries}

[{id} model card](https://huggingface.co/{id}/blob/{m["sha"]}/README.md) · {references}

## Snapshot

[Compare the sample](../../catalog/?task={t}) · [Inspect {id}](../../models/{rows[id]["slug"]}/)

Ranked by downloads. Verify the model card before relying on a task label. [Hub filter](https://huggingface.co/models?pipeline_tag={t}) · [Source manifest](../../files/manifest.json)
""")
for l in Path("scripts/picks.tsv").read_text().splitlines():
    id, t, p, n = l.split("|")
    detail(read("extra-" + id.replace("/", "_")), t, p, n, leader=False)
data = list(rows.values())
save("models.json", data)
save("inventory.json", files)
assert bundles.keys() == files.keys() == profiles.keys()
save("bundles.json", bundles)
flat = [
    {k: (json.dumps(v) if isinstance(v, dict) else v) for k, v in r.items()}
    for r in data
]
keys = list(dict.fromkeys(k for r in flat for k in r))
with (out / "models.csv").open("w") as f:
    w = csv.DictWriter(f, keys)
    w.writeheader()
    w.writerows(flat)
db = out / "models.sqlite"
db.unlink(missing_ok=True)
with sqlite3.connect(db) as c:
    c.execute("create table models (" + ",".join(keys) + ", primary key(id))")
    c.executemany(
        "insert into models values (" + ",".join("?" for k in keys) + ")",
        [[r.get(k) for k in keys] for r in flat],
    )
print(len(data), len(files), sum(r["bytes"] or 0 for r in data))
