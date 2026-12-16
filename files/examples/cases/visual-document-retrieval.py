"""Compute a late-interaction page score

Rows index query tokens and columns index page patches. Each value is a similarity between one token and one patch. The sum of the best match in every row rewards pages with evidence for several query concepts. The winning patches need not occupy the same location.

Page B wins with 1.6 even though page A contains the strongest single match. Print the winning patch IDs and map them to page coordinates for an inspection view. Common header words can contribute repeated high scores even when a chart is unrelated.
"""

pages = {"A": [[0.9, 0.1], [0.2, 0.6]], "B": [[0.2, 0.8], [0.8, 0.1]]}
scores = {}
for name, rows in pages.items():
    scores[name] = sum(max(row) for row in rows)
    print(name, scores[name], [row.index(max(row)) for row in rows])
assert max(scores, key=scores.get) == "B"
