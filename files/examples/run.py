"""Offline inference demonstrations. Pass a local checkpoint directory."""

import os, sys, time, json, wave

os.environ["HF_HUB_OFFLINE"] = "1"
import torch, numpy as np
from transformers import AutoTokenizer, AutoModel, AutoModelForCausalLM
from PIL import Image, ImageDraw

mode, path = sys.argv[1:]
torch.manual_seed(7)
torch.set_num_threads(4)


@torch.inference_mode()
def run():
    if mode == "image":
        from diffusers import DDPMPipeline

        pipe = DDPMPipeline.from_pretrained(path)
        pipe(num_inference_steps=20).images[0].save("sample.png")
        return
    if mode == "speech":
        from transformers import pipeline

        with wave.open("voice.wav") as f:
            assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (
                1,
                16000,
                2,
            )
            x = (
                np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").astype(
                    "float32"
                )
                / 32768
            )
        print(pipeline("automatic-speech-recognition", model=path)(x))
        return
    if mode == "vision":
        from transformers import AutoProcessor, AutoModelForVision2Seq

        p = AutoProcessor.from_pretrained(path)
        m = AutoModelForVision2Seq.from_pretrained(path)
        image = Image.new("RGB", (384, 384), "white")
        ImageDraw.Draw(image).rectangle((40, 40, 340, 340), fill="red")
        msg = [
            dict(
                role="user",
                content=[
                    dict(type="image"),
                    dict(type="text", text="What color is the square?"),
                ],
            )
        ]
        batch = p(
            text=p.apply_chat_template(msg, add_generation_prompt=True),
            images=[image],
            return_tensors="pt",
        )
        print(
            p.decode(
                m.generate(**batch, max_new_tokens=16)[0, batch.input_ids.shape[1] :],
                skip_special_tokens=True,
            )
        )
        return
    if mode == "rag":
        enc = os.environ["ENCODER"]
        docs = [
            "The museum opens at noon.",
            "The train leaves at nine.",
            "The park closes at sunset.",
        ]
        question = "When does the museum open?"
        batch = AutoTokenizer.from_pretrained(enc)(
            docs + [question], padding=True, return_tensors="pt"
        )
        h = AutoModel.from_pretrained(enc)(**batch).last_hidden_state
        v = torch.nn.functional.normalize(
            (h * batch.attention_mask.unsqueeze(-1)).sum(1)
        )
        evidence = docs[(v[:-1] @ v[-1]).argmax().item()]
        print(evidence)
    tok = AutoTokenizer.from_pretrained(path)
    m = AutoModelForCausalLM.from_pretrained(path).eval()
    if mode == "quant":
        m = torch.ao.quantization.quantize_dynamic(
            m, {torch.nn.Linear}, dtype=torch.qint8
        )
        print(
            "Dynamic int8 linear layers",
            sum("quantized.dynamic" in type(layer).__module__ for layer in m.modules()),
        )

    def reply(messages):
        ids = tok.apply_chat_template(
            messages, add_generation_prompt=True, return_tensors="pt"
        )
        with torch.inference_mode():
            out = m.generate(
                ids,
                attention_mask=torch.ones_like(ids),
                do_sample=False,
                max_new_tokens=48,
            )
        return tok.decode(out[0, len(ids[0]) :], skip_special_tokens=True)

    def ask(q):
        return reply([dict(role="user", content=q)])

    if mode == "api":
        from http.server import HTTPServer, BaseHTTPRequestHandler

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                if self.path != "/v1/chat/completions":
                    return self.send_error(404)
                try:
                    n = int(self.headers["Content-Length"])
                    assert 0 < n <= 4096
                    answer = reply(json.loads(self.rfile.read(n))["messages"])
                except Exception:
                    return self.send_error(400)
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(
                    json.dumps(
                        dict(
                            choices=[
                                dict(
                                    index=0,
                                    message=dict(role="assistant", content=answer),
                                    finish_reason="stop",
                                )
                            ]
                        )
                    ).encode()
                )

        HTTPServer(("127.0.0.1", 8088), Handler).serve_forever()
    elif mode == "rag":
        print(ask("Use this source: " + evidence + " " + question))
    elif mode in ("eval", "quant"):
        import resource

        for q, gold in [("2+2", "4"), ("8-3", "5"), ("6*7", "42")]:
            t = time.perf_counter()
            answer = ask("Return only the number: " + q)
            print(
                q,
                repr(answer),
                answer.strip() == gold,
                round(time.perf_counter() - t, 3),
                "seconds",
                resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "peak RSS (KiB on Linux)",
            )
    elif mode == "chat":
        print(ask("Explain why the sky appears blue in two sentences."))
    else:
        raise ValueError(mode)


run()
