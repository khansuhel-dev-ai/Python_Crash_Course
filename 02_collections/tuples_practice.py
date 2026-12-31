"""
Topic: Python Collections — Tuples (Ordered, Immutable, Hashable)
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Practical Examples Included:
1. Tuple creation & the single-element comma gotcha
2. Packing, unpacking, extended unpacking (*rest), and swapping variables
3. Immutability nuance (tuple holding a mutable list)
4. Using tuples as dictionary keys (GPS Coordinates -> City)
5. namedtuple for readable lightweight records
6. Returning multiple values from a function

Run:
    python3 02_collections/tuples_practice.py
"""

from collections import namedtuple


def print_section(title: str) -> None:
    print(f"\n{'=' * 60}\n  {title}\n{'=' * 60}")


def basics_and_gotchas_demo() -> None:
    print_section("1. CREATION & SINGLE-ELEMENT GOTCHA")
    rgb_green = (34, 197, 94)
    not_a_tuple = (42)       # just an int in parentheses!
    single_tuple = (42,)     # trailing comma makes it a tuple

    print(f"RGB color tuple     : {rgb_green} (type: {type(rgb_green).__name__})")
    print(f"(42) type           : {type(not_a_tuple).__name__}   <-- NOT a tuple")
    print(f"(42,) type          : {type(single_tuple).__name__} <-- IS a tuple")

    # Methods available on tuples: only count() and index()
    grades = ("A", "B", "A", "C", "A", "B")
    print(f"grades.count('A')   : {grades.count('A')}")
    print(f"grades.index('C')   : {grades.index('C')}")
    print(f"Slice grades[1:4]   : {grades[1:4]}")


def packing_and_unpacking_demo() -> None:
    print_section("2. PACKING, UNPACKING & SWAPPING")
    # Packing (parentheses are optional)
    server = "api.example.com", 443, "https"
    host, port, protocol = server
    print(f"Endpoint            : {protocol}://{host}:{port}")

    # Extended unpacking with *
    leaderboard = ("Aisha", "Ben", "Carlos", "Diya", "Ethan")
    winner, runner_up, *others = leaderboard
    print(f"Winner              : {winner}")
    print(f"Runner-up           : {runner_up}")
    print(f"Other finalists     : {others}")

    # Clean Pythonic swap (uses tuple packing & unpacking)
    x, y = 10, 99
    x, y = y, x
    print(f"Swapped x, y        : x={x}, y={y}")


def immutability_nuance_demo() -> None:
    print_section("3. IMMUTABILITY & ITS FAMOUS NUANCE")
    point = (10, 20)
    try:
        point[0] = 99  # type: ignore[index]
    except TypeError as exc:
        print(f"Reassigning tuple[0]: Blocked! ({exc})")

    # A tuple cannot change WHICH objects it points to,
    # but a mutable object inside it can still be mutated.
    student_record = ("Suhel", ["Python", "Java"])
    student_record[1].append("SQL")
    print(f"Mutable list inside : {student_record}")


def tuple_as_dict_key_demo() -> None:
    print_section("4. PRACTICAL: GPS COORDINATES AS DICTIONARY KEYS")
    # Lists cannot be dictionary keys (unhashable); tuples CAN!
    cities: dict[tuple[float, float], str] = {
        (19.0760, 72.8777): "Mumbai, India",
        (28.6139, 77.2090): "New Delhi, India",
        (51.5072, -0.1276): "London, UK",
        (40.7128, -74.0060): "New York, USA",
    }

    for coords, city in cities.items():
        lat, lon = coords
        print(f"  ({lat:>7.4f}, {lon:>8.4f})  ->  {city}")


def namedtuple_demo() -> None:
    print_section("5. PRACTICAL: NAMEDTUPLE FOR ORDER RECORDS")
    Order = namedtuple("Order", ["order_id", "customer", "total", "status"])
    orders = [
        Order("ORD-101", "Aarav", 149.99, "Shipped"),
        Order("ORD-102", "Maya", 89.50, "Delivered"),
        Order("ORD-103", "Noah", 230.00, "Processing"),
    ]

    for order in orders:
        print(f"  {order.order_id} | {order.customer:<8} | ${order.total:>7.2f} | {order.status}")


def min_max_avg(numbers: list[float]) -> tuple[float, float, float]:
    """Return (minimum, maximum, average) packed as a tuple."""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


def return_multiple_values_demo() -> None:
    print_section("6. RETURNING MULTIPLE VALUES + TUPLE vs LIST")
    response_times_ms = [120.5, 98.2, 145.0, 88.9, 110.4]
    low, high, avg = min_max_avg(response_times_ms)
    print(f"API latency (ms)    : {response_times_ms}")
    print(f"Min / Max / Avg     : {low} / {high} / {avg:.2f} ms")

    print("\n  Quick Comparison (Tuple vs List):")
    print("  - Tuple: Immutable | Fixed records       | Hashable*  | Faster & smaller")
    print("  - List : Mutable   | Growing collections | Unhashable | Rich edit methods")
    print("  (*if all elements inside the tuple are hashable)")


def main() -> None:
    basics_and_gotchas_demo()
    packing_and_unpacking_demo()
    immutability_nuance_demo()
    tuple_as_dict_key_demo()
    namedtuple_demo()
    return_multiple_values_demo()


if __name__ == "__main__":
    main()
