"""One educational update on a local SmolLM2 base."""

import sys, torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

mode, path = sys.argv[1:]
assert mode in ("sft", "lora", "qlora", "dpo")
torch.manual_seed(7)
tok = AutoTokenizer.from_pretrained(path, local_files_only=True)
opts = {}
if mode == "qlora":
    assert torch.cuda.is_available()
    opts = dict(
        device_map={"": 0},
        quantization_config=BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.float16,
        ),
    )
model = AutoModelForCausalLM.from_pretrained(path, local_files_only=True, **opts)
if mode == "qlora":
    model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=False)
if mode != "sft":
    model = get_peft_model(
        model,
        LoraConfig(
            r=8,
            lora_alpha=16,
            target_modules=["q_proj", "v_proj"],
            task_type="CAUSAL_LM",
        ),
    )
model.eval()  # disable dropout while keeping gradients
opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=1e-4)


def score(question, answer):
    prompt = tok.encode("Question: " + question + "\nAnswer:", add_special_tokens=False)
    target = tok.encode(" " + answer, add_special_tokens=False) + [tok.eos_token_id]
    x = torch.tensor([prompt + target], device=model.device)
    y = x.clone()
    y[:, : len(prompt)] = -100
    return -model(x, labels=y, use_cache=False).loss * len(target)


pairs = [("Two plus two?", "Four", "Five"), ("Color of snow?", "White", "Green")]


def margin(q, good, bad):
    return score(q, good) - score(q, bad)


for example in pairs:
    if mode == "dpo":
        with torch.no_grad(), model.disable_adapter():
            ref = margin(*example)
        loss = -torch.nn.functional.logsigmoid(0.1 * (margin(*example) - ref))
    else:
        loss = -score(*example[:2])
    print(mode, loss.item())
    (loss / len(pairs)).backward()
opt.step()
model.save_pretrained("output-" + mode)
tok.save_pretrained("output-" + mode)
