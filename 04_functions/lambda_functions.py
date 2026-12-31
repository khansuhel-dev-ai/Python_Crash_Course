"""
Topic: Lambda (Anonymous) Functions & Functional Helpers
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Practical Examples Included:
1. Lambda syntax vs regular `def`
2. Sorting complex records with `sorted(..., key=lambda ...)`
3. Transforming & filtering data with `map()`, `filter()`, and `reduce()`
4. Finding extremes with `min()` / `max()` + lambda
5. Dispatch table of lambdas (Unit Converter)
6. Closure factory + the late-binding loop gotcha (and fix!)
7. Readability tip: lambda vs list comprehensions vs def

Run:
    python3 04_functions/lambda_functions.py
"""

from functools import reduce


def print_section(title: str) -> None:
    print(f"\n{'=' * 62}\n  {title}\n{'=' * 62}")


def basics_demo() -> None:
    print_section("1. LAMBDA SYNTAX vs REGULAR def")

    def square_def(x: int) -> int:
        return x * x

    square_lam = lambda x: x * x  # noqa: E731 (demo only; prefer def if naming it)
    print(f"  square_def(6)  = {square_def(6)}")
    print(f"  square_lam(6)  = {square_lam(6)}")
    print("  Best practice: use lambdas inline (as key/callback), not as named vars.")


def sorting_records_demo() -> None:
    print_section("2. SORTING PRODUCT CATALOG WITH sorted() + lambda")
    products = [
        {"name": "Keyboard", "category": "Tech", "price": 89.0, "rating": 4.6},
        {"name": "Notebook", "category": "Office", "price": 12.0, "rating": 4.2},
        {"name": "Monitor", "category": "Tech", "price": 299.0, "rating": 4.8},
        {"name": "Desk Lamp", "category": "Office", "price": 35.0, "rating": 4.5},
        {"name": "Mouse", "category": "Tech", "price": 29.0, "rating": 4.4},
    ]

    # Multi-key sort: by category ascending, then price descending
    by_cat_and_price = sorted(products, key=lambda p: (p["category"], -p["price"]))
    print("  Sorted by category (A-Z), then price (high -> low):")
    for p in by_cat_and_price:
        print(f"    {p['category']:<7} | {p['name']:<10} | ${p['price']:>6.2f} | Rating {p['rating']}")

    top_rated = max(products, key=lambda p: p["rating"])
    cheapest = min(products, key=lambda p: p["price"])
    print(f"\n  Top rated : {top_rated['name']} ({top_rated['rating']})")
    print(f"  Cheapest  : {cheapest['name']} (${cheapest['price']:.2f})")


def map_filter_reduce_demo() -> None:
    print_section("3. DATA PIPELINE: filter() -> map() -> reduce()")
    orders = [
        {"id": 1, "amount": 120.0, "paid": True},
        {"id": 2, "amount": 45.0, "paid": False},
        {"id": 3, "amount": 250.0, "paid": True},
        {"id": 4, "amount": 80.0, "paid": True},
        {"id": 5, "amount": 60.0, "paid": False},
    ]

    # 1) Keep only paid orders
    paid_orders = list(filter(lambda o: o["paid"], orders))
    # 2) Add 10% shipping fee to each paid order amount
    amounts_with_shipping = list(map(lambda o: round(o["amount"] * 1.10, 2), paid_orders))
    # 3) Sum all amounts with reduce()
    total_revenue = reduce(lambda acc, val: acc + val, amounts_with_shipping, 0.0)

    print(f"  Paid order totals (+10% ship) : {amounts_with_shipping}")
    print(f"  Total revenue (reduce)        : ${total_revenue:,.2f}")

    # Equivalent Pythonic comprehension (often easier to read!)
    pythonic_total = sum(round(o["amount"] * 1.10, 2) for o in orders if o["paid"])
    print(f"  Same via comprehension + sum(): ${pythonic_total:,.2f}")


def unit_converter_demo() -> None:
    print_section("4. PRACTICAL: LAMBDA DISPATCH TABLE (UNIT CONVERTER)")
    converters = {
        "c_to_f": lambda c: round((c * 9 / 5) + 32, 2),
        "f_to_c": lambda f: round((f - 32) * 5 / 9, 2),
        "km_to_mi": lambda km: round(km * 0.621371, 2),
        "kg_to_lb": lambda kg: round(kg * 2.20462, 2),
    }

    samples = [
        ("c_to_f", 25, "°C", "°F"),
        ("f_to_c", 98.6, "°F", "°C"),
        ("km_to_mi", 10, "km", "mi"),
        ("kg_to_lb", 70, "kg", "lb"),
    ]
    for key, val, src_u, dst_u in samples:
        converted = converters[key](val)
        print(f"  {val:>5} {src_u:<2}  ->  {converted:>6} {dst_u}")


def closure_gotcha_demo() -> None:
    print_section("5. LAMBDA CLOSURES & LATE-BINDING GOTCHA")
    # Multiplier factory
    double = (lambda factor: lambda x: x * factor)(2)
    triple = (lambda factor: lambda x: x * factor)(3)
    print(f"  double(7) = {double(7)}, triple(7) = {triple(7)}")

    # Late-binding trap inside loops
    buggy = [lambda x: x + i for i in range(3)]
    fixed = [lambda x, i=i: x + i for i in range(3)]
    print(f"  Buggy [fn(10) for fn in buggy] : {[fn(10) for fn in buggy]}  <-- all used i=2!")
    print(f"  Fixed [fn(10) for fn in fixed] : {[fn(10) for fn in fixed]}  <-- default arg captured i")


def main() -> None:
    basics_demo()
    sorting_records_demo()
    map_filter_reduce_demo()
    unit_converter_demo()
    closure_gotcha_demo()


if __name__ == "__main__":
    main()
