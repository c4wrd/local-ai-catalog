---
title: "Compare two local language model installations"
---
Suppose a workstation can run both native Qwen2.5-0.5B-Instruct and a smaller GGUF conversion. You want to decide which to keep for ticket routing. The smaller installation saves space only if it meets the same operational requirements. This example separates the cost of a wrong route from the cost of unusable output.

## Freeze a task contract

The consumer strips surrounding whitespace and accepts exactly BILLING or ACCESS. Everything else goes to a human. In production a ticket may involve both issues. Define an escalation policy before scoring ambiguous cases. Keep those in a separate test slice. Save the following as `tickets.json` next to [probe.py](../../files/examples/probe.py) and [probes.json](../../files/examples/probes.json).

```json
[
  ["invoice", "My invoice shows the same fee twice.", "BILLING"],
  ["login", "I forgot my password.", "ACCESS"],
  ["negation", "I can sign in. My refund has not arrived.", "BILLING"],
  ["contrast", "The invoice is correct but I cannot log in.", "ACCESS"],
  ["spanish", "No puedo entrar en mi cuenta.", "ACCESS"],
  ["short", "Double charge", "BILLING"]
]
```

The last four examples test different failure modes. A model can overreact to “sign in”, prefer the earliest noun, ignore a second language or require a full sentence. Six cases illustrate a method. They provide little evidence about the frequency of real failures.

## Collect paired responses

Start the first [local server](../runtime-recipes/). Save this script as `compare.py`. It reuses the probe client, keeps the expected label outside the request and writes a JSON line after every response. Choose a new output file per run.

```python
import json, sys, time
from pathlib import Path
from probe import request, serve, grade

rank = int(sys.argv[1])
assert rank in (15, 88)
case = json.loads(Path("probes.json").read_text())[rank - 1]
tickets = json.loads(Path("tickets.json").read_text())
for name, text, gold in tickets:
    trial = dict(case, target=gold, prompt=(
        "Route this request to BILLING or ACCESS. "
        "Reply with the label only. " + text))
    route, body = request(trial, "local")
    start = time.perf_counter()
    response = serve(8080, route, body)
    seconds = time.perf_counter() - start
    print(json.dumps(dict(name=name, trial=trial, response=response,
                          grade=grade(trial, response), seconds=seconds)),
          flush=True)
```

Run `python compare.py 15 > native.jsonl`. Stop the first server, load the conversion, confirm the served alias and run `python compare.py 88 > converted.jsonl`. Use the same server API for both. The native CPU command on the examples page loads weights on every invocation and its wall time is unsuitable for comparison with a warm server.

Record the digest of the actual weight files, parent revision if known, prompt template, runtime build, thread count, accelerator, context limit and cache policy alongside the two files. A temperature of zero requests greedy decoding on many servers. Parallel reductions and ties can still produce different tokens. Repeat critical examples.

## Score without accepting a partial run

```python
import json
from pathlib import Path
tickets = json.loads(Path("tickets.json").read_text())
names = [row[0] for row in tickets]
for path in ("native.jsonl", "converted.jsonl"):
    rows = [json.loads(s) for s in Path(path).read_text().splitlines()]
    if [r["name"] for r in rows] != names:
        raise ValueError("Missing, repeated or reordered ticket")
    wrong = review = 0
    for r, (_, text, gold) in zip(rows, tickets):
        if r["trial"]["target"] != gold or not r["trial"]["prompt"].endswith(text):
            raise ValueError("Fixture changed")
        label = (r["response"]["answer"] or "").strip()
        if label not in ("BILLING", "ACCESS") or r["grade"] == "truncated":
            review += 1
        elif label != gold:
            wrong += 1
    print(path, "correct", len(rows)-wrong-review, "wrong", wrong,
          "review", review, "cost", 8*wrong + 2*review)
```

For illustration, if A returns five correct labels and one wrong label, its cost is 8 units. B with four correct labels and two invalid strings costs 4 units. B has lower accuracy and lower cost under these assumptions. If human review costs 5 units, B costs 10 and A wins. Estimate those costs from the intended workflow. Check the review queue can absorb the volume.

## Explain a regression before archiving

1. Compare each failed request byte for byte, excluding the served alias. Verify the same input reached both engines.
2. Compare rendered token IDs including the beginning token and assistant prefix. A mismatch here precedes generation. Repair the template or tokenizer first.
3. Inspect termination. If B emitted a correct label followed by a new role, verify end-of-turn handling. Keep the original failure in the report.
4. If feasible, run a higher-precision version in B's engine. A change that follows the engine can arise from template handling, kernels or sampler defaults. A change that follows precision under identical conditions warrants a larger quantization test.
5. Hold back a separate set for final acceptance after fixing prompts. Split by incident or customer to prevent near duplicates crossing the boundary.

## Measure performance separately

Measure cold startup from process launch to readiness. Record the first request separately. For steady state, warm the model, then replay prompts of controlled lengths at the intended concurrency. A non-streaming client measures end-to-end latency. It cannot infer the instant the first token appeared. With streaming, if 41 output tokens arrive between 0.4 and 2.4 seconds after submission, the 40 post-first-token intervals span 2 seconds, or 20 tokens per second. End-to-end throughput for that request is 41 divided by 2.4, about 17.1 tokens per second. Report the definition and tokenizer.

## Connections

[100 requests](../model-examples/) · [Runtime recipes](../runtime-recipes/) · [Regression testing](../../evaluation/regression-testing/) · [Cost calculator](../../practicals/calculators/)
