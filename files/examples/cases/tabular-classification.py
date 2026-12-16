"""Find leakage by entity rather than row

Suppose every row records an invoice and its customer. A random row split can put different invoices for the same customer on both sides. This can be appropriate for forecasting existing accounts, but it cannot measure performance on entirely new customers.

The first split leaks customer A. Reassigning all A records to training removes the overlap but changes the size and class balance. Report both row counts and distinct entities. For deployment on a future period, add a date cutoff as well.
"""

train = [("A", 1), ("B", 0), ("A", 0)]
test = [("A", 1), ("C", 0)]


def people(rows):
    return {customer for customer, label in rows}


overlap = people(train) & people(test)
print(sorted(overlap))
new_test = [r for r in test if r[0] not in people(train)]
assert overlap == {"A"} and not people(train) & people(new_test)
