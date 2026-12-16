"""Illustrative file budgets, always restricted to paths in the frozen inventory."""

from fnmatch import fnmatchcase
from pathlib import Path

profiles = {}
for line in Path("scripts/profiles.txt").read_text().splitlines():
    model, mode, note = line.split("|")
    assert model not in profiles
    profiles[model] = mode, note

# Every pattern must match. No online availability or loadability is inferred.
rules = {
    "voice": ("kokoro-v1_0.pth", "voices/af_heart.pt"),
    "coreml": ("openai_whisper-tiny/*",),
    "quail": ("*_s_16khz_*.aicmodel",),
    "omni": ("d1-Omni-2B-Q8_0.gguf", "mmproj-d1-Omni-2B-Q8_0.gguf"),
    "qimage": (
        "diffusion_models/qwen_image_2.1_bf16.safetensors",
        "text_encoders/qwen3vl_8b_bf16.safetensors",
        "vae/*.safetensors",
    ),
    "qedit": ("qwen-image-edit-2511-Q4_K_M.gguf",),
    "wan": (
        "split_files/diffusion_models/wan2.2_i2v_*_noise_14B_fp16.safetensors",
        "split_files/text_encoders/umt5_xxl_fp16.safetensors",
        "split_files/vae/wan_2.1_vae.safetensors",
    ),
    "adapter": ("adapter_model.safetensors", "adapter_config.json"),
    "world": ("checkpoints/libero_goal/*", "dependencies/*"),
    "ti2v": ("Wan2.2-TI2V-5B-Q4_K_M.gguf", "VAE/*.safetensors"),
    "qvision": ("UD-Q4_K_M/*.gguf", "mmproj-F16.gguf"),
    "rapid": ("v11/*Q4_K_M.gguf",),
    "torch": ("pytorch_model.bin",),
}
names = {
    "full": "Full tree pending dependency review",
    "native": "Native Safetensors",
    "torch": "Native PyTorch binary",
    "sdxl": "Diffusers component tree",
    "voice": "One voice and core model",
    "coreml": "Core ML tiny",
    "quail": "Single 16 kHz variant",
    "omni": "Q8_0 pair",
    "qimage": "BF16 component estimate",
    "qedit": "Q4_K_M weights only",
    "wan": "FP16 image-to-video stages",
    "adapter": "PEFT adapter only",
    "world": "Goal simulation checkpoint",
    "ti2v": "Q4_K_M and VAE",
    "qvision": "UD-Q4_K_M with F16 projector",
    "rapid": "v11 Q4_K_M",
}
bundles = {}


def estimate(model, files):
    mode, note = profiles[model]
    paths = [f["path"] for f in files]
    keep = {
        p
        for p in paths
        if "/" not in p
        and (
            p.endswith(
                (".json", ".txt", ".model", ".jinja", ".md", ".yaml", ".tiktoken")
            )
            or p.lower().startswith(("notice", "license", "copying"))
        )
    }
    if mode == "full":
        keep = set(paths)
    elif mode == "native":
        tensors = {p for p in paths if p.endswith(".safetensors") and "/" not in p}
        assert tensors, model
        keep.update(tensors)
        keep.update(p for p in paths if p.startswith("1_Pooling/"))
    elif mode == "sdxl":
        keep.update(
            p
            for p in paths
            if p.startswith(("tokenizer/", "tokenizer_2/", "scheduler/"))
        )
        for folder in ("text_encoder", "text_encoder_2", "unet", "vae"):
            weights = [
                p
                for p in paths
                if p.startswith(folder + "/")
                and p.endswith(".safetensors")
                and ".fp16." not in p
            ]
            assert len(weights) == 1
            keep.update(weights)
            keep.add(folder + "/config.json")
    else:
        for pattern in rules[mode]:
            matched = {p for p in paths if fnmatchcase(p, pattern)}
            assert matched, (model, pattern)
            keep.update(matched)
    assert keep and keep <= set(paths)
    selected = [f for f in files if f["path"] in keep]
    total = sum(f["bytes"] for f in files)
    cost = sum(f["bytes"] for f in selected)
    bundles[model] = dict(label=names[mode], paths=sorted(keep), bytes=cost, note=note)
    included = "\n".join(
        f"- `{f['path']}` · {f['bytes']:,} bytes"
        for f in sorted(selected, key=lambda f: -f["bytes"])[:4]
    )
    return f"""## Which files would I keep?

{note}

### {names[mode]}

| Scenario | Files | Decimal GB |
| --- | ---: | ---: |
| All recorded paths | {len(files)} | {total / 1e9:,.4f} |
| Example selection | {len(selected)} | {cost / 1e9:,.4f} |
| Difference | {len(files) - len(selected)} | {(total - cost) / 1e9:,.4f} |

Largest included paths, up to four shown

{included}

[Inspect this selection in the planner](../../catalog/?bundle={model}) · [Selection rules and limitations](../../practicals/storage-plan/)

This is a file budget. Runtime packages, access decisions, parent models and assets outside this repository need separate checks. No loading test is implied.
"""
