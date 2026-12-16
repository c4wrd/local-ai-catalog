"""Verify support cells after reordering

A question asks for total revenue in the west region. Keep stable row IDs with the monetary values. The answer should remain constant if the rows move. Matching the total alone would fail to distinguish one eastern sale from the two western ones.

The correct answer and supporting row IDs remain fixed in reverse order. An implementation that selects the eastern sale also produces 25.00. Reporting the evidence set exposes this accidental match. For currency use integer cents or decimal arithmetic to avoid rounding noise.
"""

rows = [("r1", "West", 1000), ("r2", "East", 2500), ("r3", "West", 1500)]


def answer(table):
    cells = {key: cents for key, region, cents in table if region == "West"}
    return sum(cells.values()), sorted(cells)


print(answer(rows))
assert answer(rows) == answer(reversed(rows)) == (2500, ["r1", "r3"])
