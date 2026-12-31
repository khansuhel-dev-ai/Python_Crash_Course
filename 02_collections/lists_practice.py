"""
Topic: Python Collections — Lists (Ordered, Mutable, Allows Duplicates)
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Practical Examples Included:
1. Managing a Shopping Cart (create, index, slice, add, update, remove)
2. Sorting & Querying Student Scores (sort vs sorted, key, reverse)
3. Reference vs Shallow Copy vs Deep Copy (common interview gotcha!)
4. List Comprehensions (transform, filter, flatten 2D matrix)
5. Monthly Expense Tracker using enumerate() and zip()

Run:
    python3 02_collections/lists_practice.py
"""

import copy


def print_section(title: str) -> None:
    print(f"\n{'=' * 60}\n  {title}\n{'=' * 60}")


def shopping_cart_demo() -> None:
    print_section("1. SHOPPING CART — CRUD, INDEXING & SLICING")
    cart: list[str] = ["laptop", "mouse", "keyboard", "monitor"]
    print(f"Initial cart        : {cart}")
    print(f"First item [0]      : {cart[0]}")
    print(f"Last item [-1]      : {cart[-1]}")
    print(f"Middle slice [1:3]  : {cart[1:3]}")
    print(f"Reversed [::-1]     : {cart[::-1]}")

    # Adding items
    cart.append("webcam")                     # add to end
    cart.insert(1, "laptop stand")            # insert at index 1
    cart.extend(["usb hub", "hdmi cable"])    # add multiple items
    print(f"After adding items  : {cart}")

    # Updating an item
    cart[0] = "ultrabook"
    print(f"After updating [0]  : {cart}")

    # Removing items
    cart.remove("mouse")                      # remove by value (first match)
    removed = cart.pop()                      # remove & return last item
    print(f"Popped last item    : '{removed}'")
    print(f"Final cart ({len(cart)} items): {cart}")


def sorting_and_querying_demo() -> None:
    print_section("2. STUDENT SCORES — SORTING & STATISTICS")
    scores = [78, 92, 65, 88, 92, 54, 81, 95]
    print(f"Original scores     : {scores}")
    print(f"Count of 92         : {scores.count(92)}")
    print(f"First index of 88   : {scores.index(88)}")
    print(f"Min / Max / Avg     : {min(scores)} / {max(scores)} / {sum(scores) / len(scores):.2f}")

    # sorted() returns a NEW list without modifying original
    print(f"sorted() ascending  : {sorted(scores)}")
    print(f"Original unchanged  : {scores}")

    # Custom sort using key= (sort words by length, then alphabetically)
    languages = ["Python", "Go", "Java", "C", "Rust", "Kotlin"]
    by_length = sorted(languages, key=lambda lang: (len(lang), lang))
    print(f"Sorted by length    : {by_length}")


def copying_gotcha_demo() -> None:
    print_section("3. COPY GOTCHA — ALIAS vs SHALLOW vs DEEP COPY")
    original = [[1, 2], [3, 4]]
    alias = original                  # same reference
    shallow = original.copy()         # new outer list, shared inner lists
    deep = copy.deepcopy(original)    # completely independent copy

    alias[0].append(99)
    print(f"Original (affected) : {original}")
    print(f"Alias    (same obj) : {alias}")
    print(f"Shallow  (shared!)  : {shallow}")
    print(f"Deep     (safe!)    : {deep}")


def list_comprehensions_demo() -> None:
    print_section("4. LIST COMPREHENSIONS — CLEAN & PYTHONIC")
    prices = [120, 45, 299, 80, 15, 450, 60]

    # Filter items >= 100 and apply 10% discount
    discounted_premium = [round(p * 0.9, 2) for p in prices if p >= 100]
    print(f"Original prices     : {prices}")
    print(f"Premium (10% off)   : {discounted_premium}")

    # Conditional expression inside comprehension
    labels = ["Expensive" if p >= 100 else "Budget" for p in prices]
    print(f"Price labels        : {labels}")

    # Flatten a 2D matrix into a 1D list
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [num for row in matrix for num in row]
    print(f"Flattened matrix    : {flattened}")


def expense_tracker_demo() -> None:
    print_section("5. PRACTICAL: MONTHLY EXPENSE TRACKER")
    categories = ["Rent", "Groceries", "Utilities", "Transport", "Dining", "Internet"]
    amounts = [950.00, 320.50, 110.25, 85.00, 210.75, 60.00]
    budget_alert = 200.00

    print(f"  {'#':<4} {'Category':<14} {'Amount':>10}  {'Status'}")
    print("  " + "-" * 44)
    for idx, (category, amount) in enumerate(zip(categories, amounts), start=1):
        status = "High Spend" if amount > budget_alert else "OK"
        print(f"  {idx:<4} {category:<14} ${amount:>9.2f}  {status}")

    total = sum(amounts)
    highest_idx = amounts.index(max(amounts))
    high_spend_items = [c for c, a in zip(categories, amounts) if a > budget_alert]

    print("  " + "-" * 44)
    print(f"  Total Spent         : ${total:,.2f}")
    print(f"  Average per Category: ${total / len(amounts):,.2f}")
    print(f"  Highest Category    : {categories[highest_idx]} (${amounts[highest_idx]:,.2f})")
    print(f"  Over ${budget_alert:.0f} Alert     : {', '.join(high_spend_items)}")


def main() -> None:
    shopping_cart_demo()
    sorting_and_querying_demo()
    copying_gotcha_demo()
    list_comprehensions_demo()
    expense_tracker_demo()


if __name__ == "__main__":
    main()
