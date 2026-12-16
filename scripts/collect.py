import gzip, json, hashlib, time, datetime, urllib.request, concurrent.futures
from pathlib import Path

now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
root = Path("snapshots") / now()[:10]
root.mkdir(parents=True)
log = {}


def get(name, path):
    url = "https://huggingface.co/api/" + path
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=40) as response:
                body = response.read()
            d = json.loads(body)
            b = gzip.compress(body, mtime=0)
            (root / (name + ".gz")).write_bytes(b)
            log[name] = dict(url=url, time=now(), sha256=hashlib.sha256(b).hexdigest())
            return d
        except Exception as e:
            print(name, e, flush=True)
            log[name] = dict(url=url, time=now(), error=str(e))
            time.sleep(2**attempt)
    raise RuntimeError(name)


tags = get("tags", "models-tags-by-type")
tasks = get("tasks", "tasks")


def collect(t):
    models = get(
        t,
        "models?pipeline_tag="
        + t
        + "&sort=downloads&limit=100"
        + "".join(
            "&expand[]=" + k
            for k in "sha downloads likes tags library_name pipeline_tag gated createdAt safetensors".split()
        ),
    )
    print(t, len(models), flush=True)
    if models:
        m = models[0]
        get("pick-" + t, "models/" + m["id"] + "/revision/" + m["sha"] + "?blobs=true")


for row in Path("scripts/picks.tsv").read_text().splitlines():
    model = row.split("|")[0]
    get("extra-" + model.replace("/", "_"), "models/" + model + "?blobs=true")
failures = []
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    jobs = [pool.submit(collect, x["id"]) for x in tags["pipeline_tag"]]
    for j in jobs:
        if j.exception():
            failures.append(str(j.exception()))
(root / "manifest.json").write_text(json.dumps(log, indent=2, sort_keys=True))
if failures:
    raise RuntimeError(failures)
