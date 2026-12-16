"""Train, adapt and restore a small causal decoder on CPU. Only PyTorch is needed."""

import argparse
import hashlib
import json
import math
from pathlib import Path

import torch
from torch import nn
from torch.nn import functional as F

# Disjoint combinations, shared vocabulary. Each request has exactly six tokens.
LABELS = ["billing", "access", "delivery"]
NOUNS = [
    ["invoice", "charge", "payment", "receipt"],
    ["password", "login", "account", "passcode"],
    ["parcel", "shipment", "tracking", "package"],
]
LEADS = ["inspect", "check", "review", "locate", "explain", "fix"]
TIMES = ["today", "now", "please", "again"]
VOCAB = ["<start>", "<end>", "my", "route", *LABELS, *LEADS, *TIMES, *sum(NOUNS, [])]
IDS = {w: i for i, w in enumerate(VOCAB)}
WIDTH = 48
RANK = 4
SCALE = 8 / RANK


def rows():
    splits = {"train": [], "validation": [], "test": []}
    for category, words in enumerate(NOUNS):
        for i, noun in enumerate(words):
            for j, verb in enumerate(LEADS):
                for k, when in enumerate(TIMES):
                    split = {0: "test", 1: "validation"}.get((i + j + k) % 6, "train")
                    prompt = ["<start>", verb, "my", noun, when, "route"]
                    splits[split].append(
                        [IDS[w] for w in prompt + [LABELS[category], "<end>"]]
                    )
    return {name: torch.tensor(items) for name, items in splits.items()}


class Projection(nn.Module):
    def __init__(self):
        super().__init__()
        self.base = nn.Linear(WIDTH, WIDTH)
        self.a = nn.Parameter(
            torch.randn(RANK, WIDTH) / math.sqrt(WIDTH), requires_grad=False
        )
        self.b = nn.Parameter(torch.zeros(WIDTH, RANK), requires_grad=False)
        self.active = False

    def forward(self, x):
        result = self.base(x)
        if self.active:
            result = result + SCALE * F.linear(F.linear(x, self.a), self.b)
        return result

    def merge(self):
        with torch.no_grad():
            self.base.weight.add_(SCALE * (self.b @ self.a))
            self.b.zero_()
            self.active = False


class Decoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.word = nn.Embedding(len(VOCAB), WIDTH)
        self.position = nn.Embedding(8, WIDTH)
        self.norm1 = nn.LayerNorm(WIDTH)
        self.q, self.k, self.v = Projection(), nn.Linear(WIDTH, WIDTH), Projection()
        self.out = nn.Linear(WIDTH, WIDTH)
        self.norm2 = nn.LayerNorm(WIDTH)
        self.ff = nn.Sequential(nn.Linear(WIDTH, 96), nn.GELU(), nn.Linear(96, WIDTH))
        self.head = nn.Sequential(nn.LayerNorm(WIDTH), nn.Linear(WIDTH, len(VOCAB)))

    def forward(self, ids):
        x = self.word(ids) + self.position(torch.arange(ids.size(1)))
        z = self.norm1(x)
        q, k, v = self.q(z), self.k(z), self.v(z)
        h = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.out(h)
        return self.head(x + self.ff(self.norm2(x)))

    def enable(self):
        self.requires_grad_(False)
        for layer in [self.q, self.v]:
            layer.active = True
            layer.a.requires_grad_(True)
            layer.b.requires_grad_(True)


def loss(model, batch, stage):
    # Base learns the whole sequence. Adaptation scores just label and stop.
    first = 0 if stage == "base" else 5
    logits = model(batch[:, :-1])[:, first:]
    targets = batch[:, 1 + first :]
    return F.cross_entropy(logits.reshape(-1, len(VOCAB)), targets.reshape(-1))


@torch.no_grad()
def evaluate(model, batch):
    logits = model(batch[:, :6])[:, -1]
    prediction = logits.argmax(-1)
    extended = torch.cat([batch[:, :6], prediction[:, None]], 1)
    end = model(extended)[:, -1].argmax(-1)
    right = prediction.eq(batch[:, 6])
    counts = {
        VOCAB[i]: int(prediction.eq(i).sum()) for i in sorted(set(prediction.tolist()))
    }
    return {
        "predictions": counts,
        "cases": len(batch),
        "label_correct": int(right.sum()),
        "label_and_stop": int((right & end.eq(IDS["<end>"])).sum()),
        "answer_loss": round(loss(model, batch, "answer").item(), 5),
    }


def train(model, data, stage, steps, rate):
    optimizer = torch.optim.AdamW(
        [p for p in model.parameters() if p.requires_grad], lr=rate
    )
    best = float("inf")
    history = []
    for step in range(steps + 1):
        if step % 10 == 0:
            score = evaluate(model, data["validation"])
            history.append({"step": step, **score})
            if score["answer_loss"] < best:
                best = score["answer_loss"]
                state = {k: v.detach().clone() for k, v in model.state_dict().items()}
                best_step = step
        if step == steps:
            break
        batch = data["train"][torch.randint(len(data["train"]), (24,))]
        optimizer.zero_grad(set_to_none=True)
        objective = loss(model, batch, stage)
        objective.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
    model.load_state_dict(state)
    return {"selected_step": best_step, "validation": history}


def save(directory, name, model):
    path = directory / (name + ".pt")
    torch.save(model.state_dict(), path)
    return hashlib.sha256(path.read_bytes()).hexdigest()


def restore(directory):
    report = json.loads((directory / "report.json").read_text())
    if report["vocab"] != VOCAB:
        raise ValueError("Vocabulary mismatch")
    path = directory / "merged.pt"
    if hashlib.sha256(path.read_bytes()).hexdigest() != report["merged_sha256"]:
        raise ValueError("Digest mismatch")
    net = Decoder()
    net.load_state_dict(torch.load(path, weights_only=True, map_location="cpu"))
    net.eval()
    observed = evaluate(net, rows()["test"])
    print("restored", observed)
    assert observed == report["merged_test"]
    return net


def experiment(directory, seed, base_steps=80):
    directory.mkdir(parents=True, exist_ok=False)
    torch.manual_seed(seed)
    data = rows()
    net = Decoder()
    report = {
        "base_steps": base_steps,
        "seed": seed,
        "vocab": VOCAB,
        "torch": str(torch.__version__),
        "splits": {k: len(v) for k, v in data.items()},
    }
    report["base_parameters"] = sum(
        p.numel() for p in net.parameters() if p.requires_grad
    )
    report["base"] = train(net, data, "base", base_steps, 0.003)
    report["base_sha256"] = save(directory, "base", net)
    report["base_test"] = evaluate(net, data["test"])
    before = net(data["validation"][:, :6]).detach()
    net.enable()
    assert torch.equal(before, net(data["validation"][:, :6]))
    report["adapter_parameters"] = sum(
        p.numel() for p in net.parameters() if p.requires_grad
    )
    report["adapter"] = train(net, data, "adapter", 100, 0.01)
    report["adapter_test"] = evaluate(net, data["test"])
    adapter = {k: v for k, v in net.state_dict().items() if k.endswith((".a", ".b"))}
    torch.save(adapter, directory / "adapter.pt")
    before = net(data["test"][:, :-1]).detach()
    net.q.merge()
    net.v.merge()
    after = net(data["test"][:, :-1]).detach()
    report["max_difference"] = float((before - after).abs().max())
    torch.testing.assert_close(before, after, atol=1e-4, rtol=1e-4)
    report["merged_test"] = evaluate(net, data["test"])
    report["merged_sha256"] = save(directory, "merged", net)
    (directory / "report.json").write_text(json.dumps(report, indent=2))
    for k in (
        "splits",
        "base_parameters",
        "adapter_parameters",
        "base_test",
        "adapter_test",
        "max_difference",
    ):
        print(k, report[k])
    restore(directory)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--seed", type=int, default=47)
    parser.add_argument("--base-steps", type=int, default=80)
    parser.add_argument("--restore", action="store_true")
    args = parser.parse_args()
    torch.set_num_threads(1)
    if args.restore:
        restore(args.directory)
    else:
        experiment(args.directory, args.seed, args.base_steps)
