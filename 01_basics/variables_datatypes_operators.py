"""
Topic: Variables, Data Types, Type Casting & Operators (Interactive)
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

What this program demonstrates:
1. Variables & dynamic typing (str, int, float, bool, None)
2. Inspecting types with type() and casting between types
3. Formatted output using modern f-strings
4. All core Python operators:
   - Arithmetic   (+, -, *, /, //, %, **)
   - Assignment   (+=, -=, *=)
   - Comparison   (==, !=, >, <, >=, <=)
   - Logical      (and, or, not)
   - Identity     (is, is not)
   - Membership   (in, not in)
   - Bitwise      (&, |, ^, ~, <<, >>)
   - Conditional  (ternary: x if condition else y)

Run:
    python3 01_basics/variables_datatypes_operators.py
"""


def print_header(title: str, width: int = 62) -> None:
    """Print a clean banner for each section."""
    print()
    print("=" * width)
    print(f"  {title}")
    print("=" * width)


def prompt_non_empty(label: str) -> str:
    """Keep asking until the user enters a non-empty string."""
    while True:
        value = input(f"  {label}: ").strip()
        if value:
            return value
        print("    [!] Input cannot be empty. Please try again.")


def prompt_int(label: str, min_value: int | None = None) -> int:
    """Safely read an integer from the user with optional lower bound."""
    while True:
        raw = input(f"  {label}: ").strip()
        try:
            num = int(raw)
            if min_value is not None and num < min_value:
                print(f"    [!] Please enter a number >= {min_value}.")
                continue
            return num
        except ValueError:
            print("    [!] Invalid integer. Example: 25")


def prompt_float(label: str, min_value: float | None = None) -> float:
    """Safely read a floating-point number from the user."""
    while True:
        raw = input(f"  {label}: ").strip()
        try:
            num = float(raw)
            if min_value is not None and num < min_value:
                print(f"    [!] Please enter a number >= {min_value}.")
                continue
            return num
        except ValueError:
            print("    [!] Invalid number. Example: 172.5")


def prompt_bool(label: str) -> bool:
    """Safely read a yes/no response and convert it to a bool."""
    while True:
        raw = input(f"  {label} (y/n): ").strip().lower()
        if raw in ("y", "yes", "true", "1"):
            return True
        if raw in ("n", "no", "false", "0"):
            return False
        print("    [!] Please answer 'y' or 'n'.")


def classify_bmi(bmi: float) -> str:
    """Return a human-readable BMI category."""
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal weight"
    if bmi < 30:
        return "Overweight"
    return "Obese"


def main() -> None:
    print_header("WELCOME: PYTHON VARIABLES, DATA TYPES & OPERATORS LAB")
    print(
        "  This interactive program collects a few details to build your\n"
        "  Personal Profile & Monthly Budget Report, then runs a live\n"
        "  Operator Playground on two numbers you choose."
    )

    # ------------------------------------------------------------------
    # 1. Collect User Input (Demonstrates Variables & Type Conversion)
    # ------------------------------------------------------------------
    print_header("STEP 1: ENTER YOUR DETAILS")
    full_name: str = prompt_non_empty("Full name")
    nickname_raw: str = input("  Nickname (press Enter to skip): ").strip()
    nickname: str | None = nickname_raw if nickname_raw else None
    age: int = prompt_int("Age (years)", min_value=1)
    height_cm: float = prompt_float("Height in cm (e.g. 175.5)", min_value=50.0)
    weight_kg: float = prompt_float("Weight in kg (e.g. 70.0)", min_value=10.0)
    monthly_income: float = prompt_float("Monthly income ($)", min_value=0.0)
    monthly_expenses: float = prompt_float("Monthly expenses ($)", min_value=0.0)
    is_student: bool = prompt_bool("Are you currently a student?")
    fav_lang: str = prompt_non_empty("Favorite programming language")

    print_header("STEP 2: ENTER TWO INTEGERS FOR THE OPERATORS PLAYGROUND")
    a: int = prompt_int("First integer (a)")
    b: int = prompt_int("Second integer (b)")

    # ------------------------------------------------------------------
    # 2. Data Types Inspection Table
    # ------------------------------------------------------------------
    print_header("REPORT 1: VARIABLES & DATA TYPES")
    print(f"  {'Variable':<18} {'Value':<22} {'Type':<10} {'bool(value)'}")
    print("  " + "-" * 58)
    variables = [
        ("full_name", full_name),
        ("nickname", nickname),
        ("age", age),
        ("height_cm", height_cm),
        ("weight_kg", weight_kg),
        ("monthly_income", monthly_income),
        ("monthly_expenses", monthly_expenses),
        ("is_student", is_student),
        ("fav_lang", fav_lang),
    ]
    for var_name, val in variables:
        display_val = repr(val)
        if len(display_val) > 20:
            display_val = display_val[:17] + "..."
        print(f"  {var_name:<18} {display_val:<22} {type(val).__name__:<10} {bool(val)}")

    # ------------------------------------------------------------------
    # 3. Practical Calculations: Profile, Health & Budget Summary
    # ------------------------------------------------------------------
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    annual_income = monthly_income * 12
    monthly_savings = monthly_income - monthly_expenses
    savings_rate = (monthly_savings / monthly_income * 100) if monthly_income > 0 else 0.0
    age_in_10_years = age + 10
    discount_label = "Eligible (20% off courses)" if is_student else "Standard pricing"

    # Compound assignment demo on a copy of savings
    projected_fund = monthly_savings
    projected_fund *= 12  # 1 year of savings
    projected_fund += 500.0  # bonus seed deposit

    popular_languages = ["python", "java", "javascript", "go", "rust", "c++", "typescript"]
    is_popular = fav_lang.lower() in popular_languages

    print_header("REPORT 2: PERSONAL PROFILE & BUDGET SUMMARY")
    greeting_name = nickname if nickname is not None else full_name.split()[0]
    print(f"  Hello, {greeting_name}! Here is your formatted summary:\n")
    print(f"  Full Name          : {full_name.title()}")
    print(f"  Nickname           : {nickname if nickname is not None else '(not provided - None)'}")
    print(f"  Age                : {age} years  (in 10 years: {age_in_10_years})")
    print(f"  Height / Weight    : {height_cm:.1f} cm ({height_m:.2f} m) / {weight_kg:.1f} kg")
    print(f"  BMI                : {bmi:.2f}  -> {classify_bmi(bmi)}")
    print(f"  Student Status     : {is_student}  -> {discount_label}")
    print(f"  Monthly Income     : ${monthly_income:,.2f}")
    print(f"  Monthly Expenses   : ${monthly_expenses:,.2f}")
    print(f"  Monthly Savings    : ${monthly_savings:,.2f}  ({savings_rate:.1f}% of income)")
    print(f"  Annual Income      : ${annual_income:,.2f}")
    print(f"  1-Yr Fund (+ $500) : ${projected_fund:,.2f}  (compound ops: *=, +=)")
    print(f"  Favorite Language  : {fav_lang} (in popular list? {is_popular})")

    # ------------------------------------------------------------------
    # 4. Type Casting Showcase
    # ------------------------------------------------------------------
    print_header("REPORT 3: TYPE CASTING EXAMPLES")
    raw_score = "95"
    print(f"  int('95') + 5       = {int(raw_score) + 5}   (str -> int)")
    print(f"  float('95')         = {float(raw_score)}   (str -> float)")
    print(f"  int(bmi)            = {int(bmi)}      (float -> int, truncates decimals)")
    print(f"  str(age) + ' yrs'   = '{str(age) + ' yrs'}' (int -> str)")
    print(f"  bool('') / bool('x')= {bool('')} / {bool('x')}")

    # ------------------------------------------------------------------
    # 5. Operators Playground
    # ------------------------------------------------------------------
    print_header(f"REPORT 4: OPERATORS PLAYGROUND (a = {a}, b = {b})")

    print("  [Arithmetic Operators]")
    print(f"    a + b   = {a + b}    (Addition)")
    print(f"    a - b   = {a - b}    (Subtraction)")
    print(f"    a * b   = {a * b}    (Multiplication)")
    print(f"    a ** 2  = {a ** 2}    (Exponentiation)")
    if b != 0:
        print(f"    a / b   = {a / b:.4f} (True Division -> float)")
        print(f"    a // b  = {a // b}    (Floor Division)")
        print(f"    a % b   = {a % b}    (Modulo / Remainder)")
    else:
        print("    a / b, a // b, a % b -> Skipped (cannot divide by zero!)")

    print("\n  [Comparison Operators]")
    print(f"    a == b  -> {a == b}")
    print(f"    a != b  -> {a != b}")
    print(f"    a >  b  -> {a > b}")
    print(f"    a <  b  -> {a < b}")
    print(f"    a >= b  -> {a >= b}")
    print(f"    a <= b  -> {a <= b}")

    print("\n  [Logical Operators]")
    both_positive = (a > 0) and (b > 0)
    either_even = (a % 2 == 0) or (b % 2 == 0)
    print(f"    (a > 0) and (b > 0)           -> {both_positive}")
    print(f"    (a is even) or (b is even)    -> {either_even}")
    print(f"    not (a == b)                  -> {not (a == b)}")

    print("\n  [Ternary / Conditional Expression]")
    larger = a if a >= b else b
    parity = "Even" if a % 2 == 0 else "Odd"
    print(f"    Larger of a and b             -> {larger}")
    print(f"    a ({a}) is{' ' * max(1, 23 - len(str(a)))}-> {parity}")

    print("\n  [Identity (is) vs Equality (==)]")
    list_1 = [a, b]
    list_2 = [a, b]
    list_3 = list_1
    print(f"    list_1 == list_2              -> {list_1 == list_2}   (same contents)")
    print(f"    list_1 is list_2              -> {list_1 is list_2}  (different objects in memory)")
    print(f"    list_1 is list_3              -> {list_1 is list_3}   (same object reference)")
    print(f"    nickname is None              -> {nickname is None}")

    print("\n  [Membership Operators (in / not in)]")
    print(f"    '{fav_lang.lower()}' in popular_languages{' ' * max(1, 13 - len(fav_lang))}-> {is_popular}")
    print(f"    'cobol' not in popular_languages -> {'cobol' not in popular_languages}")

    print("\n  [Bitwise Operators]")
    print(f"    a in binary : {a:b}   |   b in binary : {b:b}")
    print(f"    a & b       = {a & b:<6} (AND)")
    print(f"    a | b       = {a | b:<6} (OR)")
    print(f"    a ^ b       = {a ^ b:<6} (XOR)")
    print(f"    ~a          = {~a:<6} (NOT -> -(a + 1))")
    print(f"    a << 1      = {a << 1:<6} (Left shift / * 2)")
    print(f"    a >> 1      = {a >> 1:<6} (Right shift / // 2)")

    print_header("DONE! TRY RUNNING AGAIN WITH DIFFERENT INPUTS")


if __name__ == "__main__":
    main()
