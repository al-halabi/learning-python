from learning_python import sales, stats


def check_stats() -> None:
    """Check the stats functions against hand-calculated answers."""
    assert stats.median([1, 2, 3, 4, 5]) == 3
    assert stats.median([5, 1, 3]) == 3
    assert stats.median([4, 1, 3, 2]) == 2.5
    assert stats.median([7]) == 7
    assert stats.median([-2, -8, 0]) == -2
    assert stats.average([7]) == 7
    assert stats.average([1, 2, 3, 4, 5]) == 3
    assert stats.maximum([1, 2, 3, 4, 5]) == 5
    assert stats.maximum([-2, -8, 0]) == 0

    # Each function must raise ValueError on an empty list
    for func in (stats.average, stats.median, stats.maximum):
        try:
            func([])
        except ValueError:
            pass
        else:
            raise AssertionError(f"{func.__name__}([]) should raise ValueError")

    print("stats: all checks passed")


def run_sales_report(path: str) -> None:
    """Print the sales report and check it against hand-calculated answers."""
    rows = sales.load_sales(path)
    valid, skipped = sales.clean_rows(rows)

    print(f"\nLoaded {len(rows)} rows: {len(valid)} valid, {len(skipped)} skipped")
    for reason in skipped:
        print(f"  skipped {reason}")

    total = sales.total_amount(valid)
    by_branch = sales.sales_by(valid, "branch")
    by_date = sales.sales_by_date(valid)
    name, best_total = sales.top_performer(valid)
    avg = sales.average_sale(valid)
    products = sales.count_products(valid)

    print(f"\nTotal sales: {total:,.2f} KWD")
    print("Sales by branch:")
    for branch, amount in by_branch.items():
        print(f"  {branch}: {amount:,.2f} KWD")
    print("Sales by date:")
    for date, amount in by_date.items():
        print(f"  {date}: {amount:,.2f} KWD")
    print(f"Top performer: {name} ({best_total:,.2f} KWD)")
    print(f"Average sale: {avg:,.2f} KWD")
    print("Sales count by product:")
    for product, count in products.items():
        print(f"  {product}: {count}")

    # Hand-calculated from sales.csv after cleaning
    assert len(skipped) == 4
    assert total == 4915.5
    assert by_branch["Salmiya"] == 1830.0
    assert by_date["2026-12-06"] == 1775.5  # Fatima 1500 + Layla 275.5
    assert (name, best_total) == ("Fatima", 1830.0)
    assert round(avg, 2) == 546.17
    assert products == {"Credit Card": 4, "Personal Loan": 3, "Savings Account": 2}

    print("\nsales: all checks passed")


if __name__ == "__main__":
    check_stats()
    run_sales_report("sales.csv")
