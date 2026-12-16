"""Protect identifiers during OCR normalization

An invoice contains a document number and a total. A loosely designed scorer might parse every numeric field as a number. Here we preserve the invoice ID as text and compare amounts with decimal arithmetic. Whitespace outside a field is ignored.

The first result loses leading zeros, the second is fully correct and the third contains a letter O in the price. Keep both the raw OCR and the validated data. A parser should return an explicit failure for ambiguous values rather than silently substituting common lookalike characters.
"""

from decimal import Decimal, InvalidOperation


def grade(code, amount):
    try:
        price_ok = Decimal(amount.strip()) == Decimal("13.00")
    except InvalidOperation:
        price_ok = False
    return code.strip() == "007", price_ok


rows = [("7", "13"), (" 007 ", "13.0"), ("007", "13.OO")]
checks = [grade(*row) for row in rows]
print(checks)
assert checks == [(False, True), (True, True), (True, False)]
