---
title: Train, adapt and restore a decoder on CPU
---
You run an internal help desk. Each request must be routed to billing, account access or delivery. Can a language model learn which noun determines the destination? We will build a one-block transformer, train it on short sequences, freeze its original weights and adapt only two projections. The final check is to open the exported model in a new process with no training session available.

The point of this small model is observability. It has enough moving parts to exhibit real failure modes. You can still enumerate its vocabulary, inspect an entire validation history and check the merge on every test case. All data is invented and generated locally.

## Prepare the run

Save [route_lab.py](../../files/examples/route_lab.py) in an empty directory. It needs Python and CPU PyTorch. The recorded runs used Python 3.12 and PyTorch 2.7.1+cpu on Linux. If already installed, skip package installation. For a network-free machine follow [the wheelhouse procedure](../../preservation/dependency-preservation/) first.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
python route_lab.py run47 --seed 47
python route_lab.py run47 --restore
```

The first invocation creates a new directory and refuses to overwrite one. The second reads only the merged state and report from that directory. Reuse the same script for restoration because the checkpoint contains tensor values, while the class in the script defines the operations. The script makes no network requests and does not need pretrained weights.

## Trace one example through the data split

The generator constructs six verbs × twelve nouns × four final modifiers. Every noun belongs to exactly one class. A complete example looks like this.

```text
<start> inspect my invoice today route billing <end>
     0       7  2      17    13     3       4     1
```

The first six tokens are the prompt. Billing and the end marker form the answer. The noun is always at index 3. For a hand-written baseline, map each known noun to its class. That rule solves every example in this deliberately constrained problem. A learned model is useful here because we can compare its behavior to an exact rule.

The remainder of (noun index within its class + verb index + modifier index) divided by six assigns the split. Remainder zero goes to test, one to validation and the others to training. This yields 192 training requests and 48 in each other partition. Each split is balanced over the three destinations. Every noun is familiar, but the exact combinations differ. The example above belongs to test. Changing “inspect” to “check” moves it to validation.

The split measures recombination of familiar words. An organization receiving free-form requests needs a different test for unseen vocabulary, typos, attachments, multiple simultaneous issues and requests outside the three classes.

## Follow the tensors

| Location | Shape for one training batch | Interpretation |
| --- | --- | --- |
| Full rows | 24 × 8 | Integer IDs with the answer included |
| Input to the decoder | 24 × 7 | All except the last token |
| Word plus position representation | 24 × 7 × 48 | One learned vector per position |
| Attention scores before masking | 24 × 7 × 7 | One head compares positions within each row |
| Feed-forward expansion | 24 × 7 × 96 | Two times the hidden width |
| Output logits | 24 × 7 × 29 | One vocabulary distribution per input position |

The call to scaled dot product attention sets is_causal to true. Each query can see only its own and earlier keys. The residual path adds the attention update to the incoming state. A second residual path applies a normalized feed-forward block with a GELU nonlinearity. There is no dropout. The model has 22,253 trainable parameters in the base stage, excluding dormant adapter matrices.

At position 5 the input is “route”. The output there should predict the label. At position 6 the input is the gold label and the model predicts the stop. During evaluation the program instead feeds back the **predicted** label to test whether the model stops when given its own output. Confusing these two paths can inflate reported generation quality.

## Learn the sequence, then the answer

The first stage uses all seven next-token targets. Predicting “my” after a verb is easy. Guessing the particular verb after the start token is inherently uncertain. A decreasing average loss may reflect progress on these positions even if the destination has not been learned.

The second stage fixes the base and adds rank-four paths to query and value projections. Both source and destination width are 48. Each update contains 4 × 48 plus 48 × 4 trainable numbers. Two such projections give **768 parameters**. The stored scale is 8 / 4 = 2. A is randomly initialized and B starts at zero. The program checks that activation of the adapters leaves logits unchanged before optimization.

Only the last two targets now contribute to cross entropy. The training batches are sampled with replacement. Eighty updates of 24 rows expose the base to 1,920 rows, equivalent in volume to ten passes, without guaranteeing ten visits per row. The optimizer clips the global gradient norm to one and the run checks validation answer loss every ten updates. Within each stage it restores the state with the smallest observed validation answer loss. The test labels never control that choice.

## Read the actual results

These CPU runs used the same split and schedule. The default seed was chosen to illustrate an instructive recovery. The seeds were explored during development and these are teaching results rather than an unbiased estimate of future performance. The JSON links include the score histories and class counts.

| Seed and report | Selected base step | Base correct / 48 | Adapted correct / 48 | Adapted answer loss |
| --- | ---: | ---: | ---: | ---: |
| [7](../../files/examples/runs/seed-7.json) | 80 | 16 | 16 | 0.56087 |
| [31](../../files/examples/runs/seed-31.json) | 80 | 48 | 48 | 0.00962 |
| [47](../../files/examples/runs/seed-47.json) | 70 | 16 | 44 | 0.18092 |
| [51](../../files/examples/runs/seed-51.json) | 80 | 44 | 48 | 0.02636 |
| [65](../../files/examples/runs/seed-65.json) | 80 | 48 | 48 | 0.00967 |

Seed 7 initially predicts billing for every request. After adaptation it predicts delivery for every request. Both yield exactly one third accuracy because each class occurs 16 times. If the label is uniformly uncertain but stopping is almost certain, the expected average loss across label and stop is approximately (ln 3 + 0) / 2 = 0.5493. A loss near 0.56 is consistent with learning the format and little else.

Seed 47 gives another useful warning. At adapter step 40 the validation count is 42 correct. At step 50 it falls to 19 despite mean validation loss falling from 0.55715 to 0.47810. Accuracy depends only on the winning score. Log loss also rewards moving probability toward the correct answer when it has yet to win. Read both traces before changing the learning rate.

## Prove the exported state works

The run writes base.pt, adapter.pt, merged.pt and report.json. The adapter file contains only four matrices. To reconstruct it from the base, load the base state, attach the four matrices by name and enable the adapter paths. The following script can be run beside route_lab.py after the default run.

```python
from pathlib import Path
import torch
from route_lab import Decoder, rows, evaluate
directory = Path("run47")
net = Decoder()
net.load_state_dict(torch.load(directory / "base.pt", weights_only=True))
delta = torch.load(directory / "adapter.pt", weights_only=True)
assert set(delta) == {"q.a", "q.b", "v.a", "v.b"}
net.load_state_dict({**net.state_dict(), **delta})
net.enable()
print(evaluate(net.eval(), rows()["test"]))
```

The merge replaces each selected W with W + 2BA. It disables the added branch and zeroes B so the correction cannot be counted twice. On seed 47 the maximum absolute logit difference was approximately 0.00000215. The code checks numerical agreement, computes a digest of the saved merge and rechecks the reported metrics during restoration. A digest stored with the checkpoint helps catch accidental damage. Keep an independent trusted copy of the report for an archive.

## Change one variable

- **Remove the signal.** Replace the noun in every evaluation prompt with the same word. The other fields no longer identify a destination across the balanced category triples. Expect at most one correct label per triple for deterministic decoding.
- **Check for leakage.** Change the answer token in a full row and compare logits at position 5. They should remain fixed because the altered value lies in the future.
- **Distinguish an update from more training.** Run a control continuing to train all weights on the same answer targets for the same number of steps. The two-stage result alone cannot isolate how much improvement came from low rank, the objective change or extra optimization.
- **Stress the loader.** Restore from a separate directory containing only merged.pt and report.json. Then test with a deliberately different copy of the vocabulary in a disposable script. The vocabulary check should stop the load.

## Connections

[Supervised labels](../../post-training/supervised-fine-tuning/) · [LoRA arithmetic](../../post-training/lora/) · [Checkpoint recovery](../../training/checkpoint-recovery/) · [A smaller standard-library update](../../workshop/)
