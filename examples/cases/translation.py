"""Preserve identifiers across a translation

Focus this check on digit sequences explicitly designated as immutable identifiers. Compare their frequencies so repeated references must survive too. A set comparison would miss a dropped second mention of the same ID.

The translation preserves the first reference and loses the leading zeros in the second. The difference shows one missing 007 and an extra 7. Exclude dates and monetary amounts from this check unless the translation rules require their exact original representation.
"""

from collections import Counter
import re

source = "ID 007 replaces ID 007."
translated = "ID 007 ersetzt ID 7."


def identifiers(text):
    return Counter(re.findall(r"\bID\s+(\d+)\b", text))


a, b = identifiers(source), identifiers(translated)
print("missing", a - b, "added", b - a)
assert a - b == {"007": 1} and b - a == {"7": 1}
