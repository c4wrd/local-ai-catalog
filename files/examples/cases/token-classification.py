"""Recover complete entity spans from BIO tags

A B tag begins an entity, an I tag continues an entity of the same type and O denotes text outside an entity. Keep half-open character offsets so spaces between tokens appear naturally when slicing the original string. This example rejects malformed continuations.

The output must preserve the space between New and York. Try replacing I-LOC with I-PER. An invalid sequence should trigger the chosen repair or rejection policy. Store the pre-repair tags when comparing different decoding policies.
"""

text = "Visit New York today"
tokens = [(0, 5, "O"), (6, 9, "B-LOC"), (10, 14, "I-LOC"), (15, 20, "O")]
entities = []
active = None
for start, end, tag in tokens:
    if tag == "O":
        active = None
    elif tag.startswith("B-"):
        active = [tag[2:], start, end]
        entities.append(active)
    else:
        assert active and active[0] == tag[2:]
        active[2] = end
spans = [(label, text[a:b]) for label, a, b in entities]
print(spans)
assert spans == [("LOC", "New York")]
