"""Offline language model probes. No network activity unless --port is given."""

import argparse
import http.client
import json
from pathlib import Path
import time


def request(case, alias):
    body = dict(model=alias, max_tokens=case["limit"], temperature=0, stream=False)
    if case["mode"] == "chat":
        body["messages"] = [{"role": "user", "content": case["prompt"]}]
        return "/v1/chat/completions", body
    body["prompt"] = case["prompt"]
    return "/v1/completions", body


def serve(port, route, body):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=180)
    try:
        conn.request(
            "POST", route, json.dumps(body), {"Content-Type": "application/json"}
        )
        response = conn.getresponse()
        raw = response.read(1048577)
        if response.status != 200 or len(raw) > 1048576:
            raise ValueError((response.status, raw[:300]))
        result = json.loads(raw)
        choice = result["choices"][0]
        answer = choice["message"]["content"] if "messages" in body else choice["text"]
        return dict(
            answer=answer,
            finish=choice.get("finish_reason"),
            usage=result.get("usage"),
            reported_model=result.get("model"),
        )
    finally:
        conn.close()


def native(directory, body):
    import os

    os.environ["HF_HUB_OFFLINE"] = "1"
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM

    path = directory.resolve(strict=True)
    tok = AutoTokenizer.from_pretrained(
        path, local_files_only=True, trust_remote_code=False
    )
    if "messages" in body:
        ids = tok.apply_chat_template(
            body["messages"],
            add_generation_prompt=True,
            tokenize=True,
            return_tensors="pt",
        )
    else:
        ids = tok(body["prompt"], return_tensors="pt").input_ids
    net = AutoModelForCausalLM.from_pretrained(
        path,
        local_files_only=True,
        trust_remote_code=False,
        use_safetensors=True,
        torch_dtype=torch.float32,
    ).eval()
    with torch.inference_mode():
        full = net.generate(
            ids,
            attention_mask=torch.ones_like(ids),
            max_new_tokens=body["max_tokens"],
            do_sample=False,
            num_beams=1,
        )
    new = full[0, ids.shape[1] :].tolist()
    return dict(
        answer=tok.decode(new, skip_special_tokens=True),
        prompt_ids=ids[0].tolist(),
        generated_ids=new,
        raw=tok.decode(new, skip_special_tokens=False),
    )


def grade(case, result):
    answer = result["answer"]
    if not isinstance(answer, str) or not answer.strip():
        return "empty"
    if result.get("finish") == "length":
        return "truncated"
    if case["target"] is None:
        return "inspect"
    return "match" if answer.strip() == case["target"] else "mismatch"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int, choices=range(1, 101), metavar="1..100")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--port", type=int)
    group.add_argument("--cpu", type=Path)
    parser.add_argument("--alias")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--mode", choices=["chat", "completion"])
    args = parser.parse_args()
    case = json.loads(Path(__file__).with_name("probes.json").read_text())[
        args.rank - 1
    ]
    if args.mode:
        case["mode"] = args.mode
    if args.limit is not None:
        if not 1 <= args.limit <= 8192:
            parser.error("limit must be 1..8192")
        case["limit"] = args.limit
    route, body = request(case, args.alias or case["id"])
    record = dict(case=case, route=route, request=body)
    start = time.perf_counter()
    if args.port is not None or args.cpu:
        result = native(args.cpu, body) if args.cpu else serve(args.port, route, body)
        record.update(
            seconds=time.perf_counter() - start,
            result=result,
            grade=grade(case, result),
        )
    print(json.dumps(record, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
