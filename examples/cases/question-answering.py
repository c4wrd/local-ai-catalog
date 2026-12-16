"""Decode valid spans jointly

The strongest start score can occur after the strongest end score. Enumerate all start/end pairs with the end on or after the start and limit the maximum span to two tokens. In this example every token belongs to the passage, and no-answer scoring is omitted.

Independently maximizing the two arrays gives an invalid pair (2,1). Joint scoring selects “red”. For longer passages bound the search by the permitted span length. Recover the substring from source offsets so punctuation and spaces survive tokenization.
"""

tokens = ["a", "red", "car", "stopped"]
start = [0, 6, 7, 0]
end = [0, 5, 2, 0]
candidates = [
    (start[i] + end[j], i, j)
    for i in range(len(tokens))
    for j in range(i, min(i + 2, len(tokens)))
]
score, i, j = max(candidates, key=lambda row: row[0])
answer = " ".join(tokens[i : j + 1])
print(answer, score)
assert answer == "red"
