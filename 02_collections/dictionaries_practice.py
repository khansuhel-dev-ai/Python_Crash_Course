"""
Topic: Python Collections — Dictionaries (Key-Value Mapping, Ordered, Mutable)
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Practical Examples Included:
1. Core operations: safe lookup (.get), update, merge (|), pop, iteration
2. Dictionary comprehensions (discounting, filtering, inverting)
3. Word Frequency Counter (classic coding interview problem!)
4. Grouping items by category using defaultdict vs setdefault
5. Practical: E-Commerce Inventory & Invoice Checkout Calculator

Run:
    python3 02_collections/dictionaries_practice.py
"""

from collections import defaultdict


def print_section(title: str) -> None:
    print(f"\n{'=' * 60}\n  {title}\n{'=' * 60}")


def core_operations_demo() -> None:
    print_section("1. CORE DICTIONARY OPERATIONS")
    profile = {
        "name": "Suhel",
        "role": "Developer",
        "languages": ["Java", "Python"],
        "experience_years": 2,
    }

    # Safe lookup with .get() avoids KeyError
    print(f"Name                : {profile['name']}")
    print(f"City (.get default) : {profile.get('city', 'Not Specified')}")
    print(f"Has 'role' key?     : {'role' in profile}")

    # Adding, updating & merging (Python 3.9+ | operator)
    profile["experience_years"] = 3
    extra_info = {"city": "Mumbai", "open_to_work": False}
    merged = profile | extra_info
    removed_flag = merged.pop("open_to_work")
    print(f"Popped flag         : {removed_flag}")
    print(f"Merged keys         : {list(merged.keys())}")
    print("Key-Value pairs:")
    for key, value in merged.items():
        print(f"  {key:<18}: {value}")


def comprehensions_demo() -> None:
    print_section("2. DICTIONARY COMPREHENSIONS")
    menu_usd = {
        "Burger": 8.50,
        "Pizza": 12.00,
        "Salad": 7.00,
        "Pasta": 11.50,
        "Coffee": 3.50,
    }

    # Apply 15% happy-hour discount for items >= $7
    happy_hour = {item: round(price * 0.85, 2) for item, price in menu_usd.items() if price >= 7}
    print(f"Regular menu        : {menu_usd}")
    print(f"Happy hour (15% off): {happy_hour}")

    # Invert a dict (unique values -> keys)
    country_codes = {"IN": "India", "US": "United States", "GB": "United Kingdom"}
    name_to_code = {name: code for code, name in country_codes.items()}
    print(f"Inverted codes      : {name_to_code}")


def word_frequency_demo() -> None:
    print_section("3. INTERVIEW CLASSIC: WORD FREQUENCY COUNTER")
    text = "Python is simple, Python is powerful, and clean code is readable code."
    cleaned = text.lower().replace(",", "").replace(".", "")

    freq: dict[str, int] = {}
    for word in cleaned.split():
        freq[word] = freq.get(word, 0) + 1

    # Rank words by highest frequency, then alphabetically
    ranked = sorted(freq.items(), key=lambda pair: (-pair[1], pair[0]))
    print(f"Input sentence:\n  \"{text}\"\n")
    print("  Top words:")
    for word, count in ranked[:5]:
        bar = "#" * count
        print(f"  {word:<12} : {count}  {bar}")


def grouping_demo() -> None:
    print_section("4. GROUPING DATA BY CATEGORY (defaultdict)")
    employees = [
        ("Aarav", "Backend"),
        ("Maya", "Frontend"),
        ("Liam", "Backend"),
        ("Diya", "Data"),
        ("Noah", "Frontend"),
        ("Zara", "Backend"),
    ]

    teams: dict[str, list[str]] = defaultdict(list)
    for name, dept in employees:
        teams[dept].append(name)

    for dept, members in teams.items():
        print(f"  {dept:<10}: {', '.join(members)}")


def inventory_checkout_demo() -> None:
    print_section("5. PRACTICAL: E-COMMERCE INVENTORY & CHECKOUT")
    inventory: dict[str, dict[str, float | int]] = {
        "LAP-01": {"name": "Ultrabook 14\"", "price": 999.00, "stock": 4},
        "MOU-02": {"name": "Wireless Mouse", "price": 29.50, "stock": 12},
        "KEY-03": {"name": "Mech Keyboard", "price": 89.00, "stock": 2},
        "MON-04": {"name": "27\" 4K Monitor", "price": 349.00, "stock": 0},
    }
    customer_order = {"LAP-01": 1, "MOU-02": 2, "KEY-03": 2, "MON-04": 1}

    subtotal = 0.0
    print(f"  {'Item':<18} {'Qty':>4} {'Unit':>9} {'Line Total':>12}  {'Note'}")
    print("  " + "-" * 58)

    for sku, qty in customer_order.items():
        product = inventory.get(sku)
        if not product:
            continue

        name = str(product["name"])
        price = float(product["price"])
        stock = int(product["stock"])

        if stock == 0:
            print(f"  {name:<18} {0:>4} ${price:>8.2f} ${0:>11.2f}  Out of stock")
            continue

        purchased = min(qty, stock)
        line_total = purchased * price
        subtotal += line_total
        product["stock"] = stock - purchased

        note = "Low stock!" if product["stock"] == 0 else f"{product['stock']} left"
        print(f"  {name:<18} {purchased:>4} ${price:>8.2f} ${line_total:>11.2f}  {note}")

    tax = subtotal * 0.08
    grand_total = subtotal + tax
    print("  " + "-" * 58)
    print(f"  {'Subtotal':<33} ${subtotal:>11,.2f}")
    print(f"  {'Tax (8%)':<33} ${tax:>11,.2f}")
    print(f"  {'Grand Total':<33} ${grand_total:>11,.2f}")


def main() -> None:
    core_operations_demo()
    comprehensions_demo()
    word_frequency_demo()
    grouping_demo()
    inventory_checkout_demo()


if __name__ == "__main__":
    main()
