"""Load, clean and summarise the sales CSV."""

import csv
from pathlib import Path

REQUIRED_FIELDS = ("date", "branch", "salesperson", "product", "amount")


def load_sales(path: str | Path) -> list[dict[str, str]]:
    """Read the sales CSV and return one dict per row.

    Raises FileNotFoundError if the file does not exist.
    """
    with Path(path).open(mode="r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def clean_rows(rows: list[dict[str, str]]) -> tuple[list[dict], list[str]]:
    """Return (valid_rows, skip_reasons).

    - Strips spaces from every field, so "Salmiya " and "Salmiya" match.
    - Skips rows with a missing field or an amount that is not a number.
    - Skips negative amounts: the file has no refund column, so a negative
      value cannot be told apart from a typo. Treating it as a data error is
      the safer choice until the business confirms refunds are recorded this way.
    - Converts amount to float in every valid row.
    """
    valid: list[dict] = []
    skipped: list[str] = []

    for line_number, raw_row in enumerate(rows, start=2):  # line 1 is the header
        row = {key.strip(): (value or "").strip() for key, value in raw_row.items()}

        missing = [field for field in REQUIRED_FIELDS if not row.get(field)]
        if missing:
            skipped.append(f"row {line_number}: missing {', '.join(missing)}")
            continue

        try:
            amount = float(row["amount"])
        except ValueError:
            skipped.append(f"row {line_number}: amount {row['amount']!r} is not a number")
            continue

        if amount < 0:
            skipped.append(f"row {line_number}: negative amount {amount}")
            continue

        row["amount"] = amount
        valid.append(row)

    return valid, skipped


def total_amount(rows: list[dict]) -> float:
    """Return the sum of all amounts."""
    return sum((row["amount"] for row in rows), start=0.0)


def sales_by(rows: list[dict], field: str) -> dict[str, float]:
    """Return the total amount grouped by a column, e.g. 'branch' or 'salesperson'."""
    totals: dict[str, float] = {}
    for row in rows:
        key = row[field]
        totals[key] = totals.get(key, 0.0) + row["amount"]
    return totals


def sales_by_date(rows: list[dict]) -> dict[str, float]:
    """Return the total amount per date."""
    return sales_by(rows, "date")


def top_performer(rows: list[dict]) -> tuple[str, float]:
    """Return (salesperson, total) for the salesperson with the highest total."""
    totals = sales_by(rows, "salesperson")
    if not totals:
        raise ValueError("No sales to rank")
    best = max(totals, key=totals.get)
    return best, totals[best]


def average_sale(rows: list[dict]) -> float:
    """Return the average amount per sale."""
    if not rows:
        raise ValueError("No sales to average")
    return total_amount(rows) / len(rows)


def count_products(rows: list[dict]) -> dict[str, int]:
    """Return how many sales each product had."""
    counts: dict[str, int] = {}
    for row in rows:
        product = row["product"]
        counts[product] = counts.get(product, 0) + 1
    return counts
