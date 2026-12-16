"""Audit a summary by unique facts

Two reviewers convert a source and a proposed summary into agreed atomic fact identifiers. Count unsupported and omitted facts after deduplication. A repeated claim should not be credited several times. In a real annotation preserve the precise sentence or page backing each fact.

The summary repeats the launch date, omits the venue and invents a price. Precision and recall are both two thirds in this example. Treating dates as a set without linking each date to its event would fail to detect swapped dates. Fact IDs must represent complete propositions.
"""

required = {"opens_Monday", "venue_hall", "closes_Friday"}
claims = ["opens_Monday", "opens_Monday", "closes_Friday", "price_five"]
said = set(claims)
correct = required & said
print("invented", sorted(said - required), "missing", sorted(required - said))
print(len(correct) / len(said), len(correct) / len(required))
assert said - required == {"price_five"} and required - said == {"venue_hall"}
