# Practice checkpoints

Try each task before opening the answer. Run your solution on the examples and then invent another boundary case.

## 1. Invoice totals

Write `invoice_total(items, *, delivery_cents=0)`. Each item is a pair of unit price in integer cents and quantity. For `[(125, 2), (300, 1)]` with a delivery fee of 50, the result is 600. An empty invoice with no delivery should total zero. Reject negative prices, quantities, and fees.

Hint. Validate each pair in a loop and accumulate an integer total.

<details>
<summary>Worked answer</summary>

```python
def invoice_total(items, *, delivery_cents=0):
    if delivery_cents < 0:
        raise ValueError("Delivery fee cannot be negative")
    total = delivery_cents
    for unit_cents, quantity in items:
        if unit_cents < 0 or quantity < 0:
            raise ValueError("Price and quantity cannot be negative")
        total += unit_cents * quantity
    return total


assert invoice_total([(125, 2), (300, 1)], delivery_cents=50) == 600
assert invoice_total([]) == 0
```

</details>

## 2. Word frequencies

Write `top_words(lines, limit=3)` to read lines one at a time, handle mixed case, ignore punctuation, and return pairs sorted by descending count and alphabetical ties. Given `["Red, blue red", "GREEN blue."]`, return `[("blue", 2), ("red", 2), ("green", 1)]`.

Hint. A generator can produce tokens from each line and feed a `Counter`.

<details>
<summary>Worked answer</summary>

```python
from collections import Counter
import re


def top_words(lines, limit=3):
    if limit < 0:
        raise ValueError("Limit must be nonnegative")
    tokens = (
        word
        for line in lines
        for word in re.findall(r"[^\W\d_]+", line.casefold())
    )
    counts = Counter(tokens)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:limit]


assert top_words(["Red, blue red", "GREEN blue."]) == [
    ("blue", 2), ("red", 2), ("green", 1)
]
```

The expression matches runs of Unicode letters as represented by word characters excluding digits and underscores. Apostrophes and hyphens split tokens in this exercise.

</details>

## 3. Transactional imports

Extend the [expense tracker](18-Expense%20Tracker) with `import-csv PATH`. Require headers `category,cents`. Report the line number when a row is invalid. Import all rows in a single transaction, then show the totals. Test a file with an invalid second row and verify that the first row was rolled back.

Hint. Put one `with connection:` around the full import, and let validation errors escape that block before catching them in the CLI. Use the existing `add_expense()` function inside the transaction. When parsing CSV, use `reader.line_num` to report the physical line where a record ends.

## 4. Deliver a small package

Choose an extension such as category filtering, a date column, or CSV export. Write the acceptance examples first, implement the smallest version that meets them, and run the entire test suite. Install the package in a fresh virtual environment and verify the command from a different directory.
