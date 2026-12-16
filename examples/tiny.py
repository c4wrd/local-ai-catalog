"""Character language model. CPU only, no downloads."""

import math
import torch
from torch import nn

torch.manual_seed(12)
torch.set_num_threads(2)
text = "the river runs east. the river runs west. the rain falls. "
vocab = sorted(set(text))
data = torch.tensor([vocab.index(c) for c in text * 40])
width = 32
length = 16


class Decoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(len(vocab), width)
        self.position = nn.Embedding(length, width)
        self.block = nn.TransformerEncoderLayer(
            width, 4, 64, dropout=0, batch_first=True
        )
        self.out = nn.Linear(width, len(vocab))

    def forward(self, x):
        n = x.size(1)
        mask = torch.triu(torch.ones(n, n, dtype=torch.bool), diagonal=1)
        h = self.embedding(x) + self.position(torch.arange(n))
        return self.out(self.block(h, src_mask=mask))


model = Decoder()
opt = torch.optim.AdamW(model.parameters(), lr=0.005)


def loss(tokens):
    blocks = tokens.unfold(0, length + 1, 1)
    batch = blocks[torch.randint(len(blocks), (16,))]
    return nn.functional.cross_entropy(
        model(batch[:, :-1]).transpose(1, 2), batch[:, 1:]
    )


print("Uniform", math.log(len(vocab)))
for step in range(120):
    opt.zero_grad()
    loss(data[:-200]).backward()
    opt.step()
    if step % 20 == 0:
        with torch.no_grad():
            print(step, "validation on repeated pattern", loss(data[-200:]).item())
x = data[:4].view(1, -1)
for _ in range(50):
    x = torch.cat([x, model(x[:, -length:])[:, -1].argmax(-1, keepdim=True)], 1)
print("".join(vocab[i] for i in x[0]))
