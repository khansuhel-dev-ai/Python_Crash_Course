"""
Topic: Functions — Fundamentals, Scope (LEGB), Composition & First-Class Functions
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Practical Examples Included:
1. Defining clean functions with docstrings, type hints & early returns
2. Returning multiple values & composing helper functions (Invoice Generator)
3. Variable scope: LEGB rule (Local, Enclosing, Global, Built-in) & `nonlocal`
4. First-class functions: passing functions & dictionary dispatch calculator

Run:
    python3 04_functions/normal_functions.py
"""

from typing import Callable


GLOBAL_TAX_RATE = 0.08  # Module-level constant (Global scope)


def print_section(title: str) -> None:
    print(f"\n{'=' * 60}\n  {title}\n{'=' * 60}")


# ----------------------------------------------------------------------
# 1. Early Return Guard Clauses & Validation
# ----------------------------------------------------------------------
def validate_password(password: str) -> tuple[bool, str]:
    """Check whether a password meets basic security rules."""
    if len(password) < 8:
        return False, "Must be at least 8 characters long"
    if not any(ch.isupper() for ch in password):
        return False, "Must include at least one uppercase letter"
    if not any(ch.isdigit() for ch in password):
        return False, "Must include at least one digit"
    return True, "Strong password"


# ----------------------------------------------------------------------
# 2. Function Composition: Invoice Generator
# ----------------------------------------------------------------------
def calculate_subtotal(items: list[tuple[str, float, int]]) -> float:
    """Return total cost before discount and tax."""
    return sum(price * qty for _, price, qty in items)


def calculate_discount(subtotal: float, coupon: str | None) -> float:
    """Compute discount amount based on coupon code."""
    coupons = {"WELCOME10": 0.10, "DEV20": 0.20, "FLAT50": 50.0}
    if not coupon or coupon not in coupons:
        return 0.0
    value = coupons[coupon]
    return value if value > 1 else subtotal * value


def generate_invoice(
    customer: str,
    items: list[tuple[str, float, int]],
    coupon: str | None = None,
    tax_rate: float = GLOBAL_TAX_RATE,
) -> dict[str, float | str]:
    """Combine helper functions to build an invoice summary."""
    subtotal = calculate_subtotal(items)
    discount = calculate_discount(subtotal, coupon)
    taxable = max(0.0, subtotal - discount)
    tax = taxable * tax_rate
    total = taxable + tax
    return {
        "customer": customer,
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "tax": round(tax, 2),
        "total": round(total, 2),
    }


# ----------------------------------------------------------------------
# 3. Variable Scope — LEGB Rule & `nonlocal`
# ----------------------------------------------------------------------
def make_counter(start: int = 0) -> Callable[[], int]:
    """Return a counter function demonstrating enclosing scope + nonlocal."""
    count = start  # Enclosing scope

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


# ----------------------------------------------------------------------
# 4. First-Class Functions — Dispatch Table Calculator
# ----------------------------------------------------------------------
def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


OPERATIONS: dict[str, Callable[[float, float], float]] = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(op: str, a: float, b: float) -> float:
    """Look up and execute an arithmetic function dynamically."""
    func = OPERATIONS.get(op)
    if func is None:
        raise KeyError(f"Unsupported operator: {op}")
    return func(a, b)


def main() -> None:
    print_section("1. PASSWORD VALIDATOR (EARLY RETURNS & MULTIPLE RETURNS)")
    for sample in ["abc", "python123", "Python123"]:
        is_valid, reason = validate_password(sample)
        badge = "PASS" if is_valid else "FAIL"
        quoted = f"'{sample}'"
        print(f"  [{badge}] {quoted:<14} -> {reason}")

    print_section("2. INVOICE GENERATOR (FUNCTION COMPOSITION)")
    order_items = [
        ("Python Course", 49.99, 1),
        ("Mechanical Keyboard", 120.00, 1),
        ("USB-C Cable", 14.50, 2),
    ]
    invoice = generate_invoice("Suhel", order_items, coupon="DEV20")
    for label, val in invoice.items():
        if isinstance(val, float):
            print(f"  {label.title():<12}: ${val:>8.2f}")
        else:
            print(f"  {label.title():<12}: {val}")

    print_section("3. SCOPE (LEGB) & CLOSURE WITH nonlocal")
    visit_counter = make_counter(start=100)
    print(f"  Call 1: {visit_counter()}")
    print(f"  Call 2: {visit_counter()}")
    print(f"  Call 3: {visit_counter()}")

    print_section("4. FIRST-CLASS FUNCTIONS — DISPATCH CALCULATOR")
    for op, x, y in [("+", 12, 8), ("-", 20, 7), ("*", 6, 9), ("/", 15, 4)]:
        print(f"  {x} {op} {y} = {calculate(op, x, y)}")


if __name__ == "__main__":
    main()
