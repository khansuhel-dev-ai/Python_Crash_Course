"""
Topic: Control Structures, Loops, Loop Control & Structural Pattern Matching (match/case)
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Practical Examples Included:
1. if / elif / else, chained comparisons, ternary & truthiness (Loan/Ticket Pricing)
2. for loops with range(), enumerate(), zip() & nested loops (Multiplication Grid)
3. while loops (Savings Goal Simulator & PIN Retry Limit)
4. break, continue, pass & for...else (Prime Number Checker)
5. Structural Pattern Matching (match/case — Python 3.10+):
   - Literal & OR patterns
   - Guard clauses (if)
   - Sequence unpacking (CLI command router)
   - Mapping / dict patterns (API event handler)

Run:
    python3 03_control_flow/control_structures_loops_match.py
"""


def print_section(title: str) -> None:
    print(f"\n{'=' * 62}\n  {title}\n{'=' * 62}")


def conditionals_demo() -> None:
    print_section("1. CONDITIONALS: if / elif / else & CHAINED COMPARISONS")
    applicants = [
        ("Aisha", 10, False),
        ("Ben", 21, True),
        ("Carlos", 35, False),
        ("Diya", 68, False),
    ]

    for name, age, is_student in applicants:
        if age < 12:
            ticket = 8.00
            tier = "Child"
        elif 12 <= age < 65 and is_student:
            ticket = 12.00
            tier = "Student"
        elif age >= 65:
            ticket = 10.00
            tier = "Senior"
        else:
            ticket = 18.00
            tier = "Adult"

        # Ternary conditional expression
        free_popcorn = "Yes" if tier in ("Child", "Senior") else "No"
        print(f"  {name:<8} | Age {age:<2} | {tier:<8} | ${ticket:>5.2f} | Free Popcorn: {free_popcorn}")


def for_loops_demo() -> None:
    print_section("2. FOR LOOPS: range(), enumerate(), zip() & NESTED LOOPS")
    # FizzBuzz (classic quick check with range)
    fizzbuzz = []
    for n in range(1, 16):
        if n % 15 == 0:
            fizzbuzz.append("FizzBuzz")
        elif n % 3 == 0:
            fizzbuzz.append("Fizz")
        elif n % 5 == 0:
            fizzbuzz.append("Buzz")
        else:
            fizzbuzz.append(str(n))
    print(f"  FizzBuzz (1..15)  : {', '.join(fizzbuzz)}")

    # Compact multiplication table (nested loop)
    print("\n  Compact 4x4 Multiplication Table:")
    for row in range(1, 5):
        cells = "  ".join(f"{row * col:>2}" for col in range(1, 5))
        print(f"    Row {row}: {cells}")


def while_loops_demo() -> None:
    print_section("3. WHILE LOOPS: SAVINGS GOAL & PIN RETRY SIMULATION")
    # Scenario A: How many months to reach a savings goal with 0.5% monthly interest?
    balance = 500.0
    monthly_deposit = 350.0
    goal = 2500.0
    months = 0

    while balance < goal:
        balance = balance * 1.005 + monthly_deposit
        months += 1

    print(f"  Savings Goal      : ${goal:,.2f} reached in {months} months (final: ${balance:,.2f})")

    # Scenario B: PIN verification with max 3 attempts (using while ... else)
    correct_pin = "4829"
    simulated_attempts = ["1111", "2222", "4829"]
    max_attempts = 3
    attempt_no = 0

    print("\n  PIN Verification Simulation:")
    while attempt_no < max_attempts:
        entered = simulated_attempts[attempt_no]
        attempt_no += 1
        if entered == correct_pin:
            print(f"    Attempt {attempt_no}: '{entered}' -> Access Granted!")
            break
        print(f"    Attempt {attempt_no}: '{entered}' -> Wrong PIN")
    else:
        # Runs ONLY if the loop finished without hitting break
        print("    Account Locked: too many failed attempts.")


def loop_control_and_else_demo() -> None:
    print_section("4. BREAK, CONTINUE, PASS & FOR...ELSE (PRIME CHECKER)")
    transactions = [120, -50, 0, 340, -15, 9999, 80]
    print("  Processing transactions (skip <= 0, stop at suspicious >= 5000):")
    valid_total = 0
    for amount in transactions:
        if amount == 0:
            pass  # placeholder: no-op for zero-value audit entries
            continue
        if amount < 0:
            print(f"    Skipped refund/debit: {amount}")
            continue
        if amount >= 5000:
            print(f"    ALERT! Stopping at suspicious amount: ${amount}")
            break
        valid_total += amount
        print(f"    Accepted: ${amount}")
    print(f"  Total accepted before alert: ${valid_total}")

    # Find prime numbers between 2 and 25 using for...else
    primes = []
    for num in range(2, 26):
        for divisor in range(2, int(num ** 0.5) + 1):
            if num % divisor == 0:
                break
        else:
            primes.append(num)
    print(f"\n  Primes (2..25)    : {primes}")


def describe_grade(score: int) -> str:
    """match/case with guard clauses."""
    match score:
        case s if 90 <= s <= 100:
            return "A+ (Outstanding)"
        case s if 80 <= s < 90:
            return "A  (Excellent)"
        case s if 70 <= s < 80:
            return "B  (Good)"
        case s if 60 <= s < 70:
            return "C  (Pass)"
        case s if 0 <= s < 60:
            return "F  (Needs Improvement)"
        case _:
            return "Invalid score"


def handle_cli_command(command: list[str]) -> str:
    """match/case with sequence unpacking & OR patterns."""
    match command:
        case ["help" | "h"]:
            return "Commands: move <dir> <steps>, greet <name>, quit"
        case ["greet", name]:
            return f"Hello, {name.title()}! Welcome back."
        case ["move", ("north" | "south" | "east" | "west") as direction, steps]:
            return f"Moving {direction.upper()} by {steps} steps."
        case ["move", bad_dir, _]:
            return f"Unknown direction '{bad_dir}'. Use north/south/east/west."
        case ["quit" | "exit"]:
            return "Shutting down gracefully..."
        case _:
            return f"Unrecognized command: {' '.join(command)}"


def handle_api_event(event: dict) -> str:
    """match/case with dictionary/mapping patterns."""
    match event:
        case {"type": "user_signup", "user": str(user), "plan": "pro"}:
            return f"[PRO] Welcome email + onboarding scheduled for {user}"
        case {"type": "user_signup", "user": str(user)}:
            return f"[FREE] Welcome email sent to {user}"
        case {"type": "payment", "amount": amount, "status": "failed"} if amount > 100:
            return f"[HIGH PRIORITY] Retry payment alert for ${amount:.2f}"
        case {"type": "payment", "amount": amount, "status": status}:
            return f"[BILLING] Payment ${amount:.2f} -> {status}"
        case _:
            return "[INFO] Ignored unhandled event payload"


def match_case_demo() -> None:
    print_section("5. STRUCTURAL PATTERN MATCHING (match / case)")

    print("  [A] Guards — Grade Classifier:")
    for score in [96, 84, 72, 48, 110]:
        print(f"    Score {score:>3} -> {describe_grade(score)}")

    print("\n  [B] Sequence Patterns — CLI Command Router:")
    commands = [
        ["help"],
        ["greet", "suhel"],
        ["move", "north", "5"],
        ["move", "up", "2"],
        ["quit"],
    ]
    for cmd in commands:
        print(f"    {str(cmd):<28} -> {handle_cli_command(cmd)}")

    print("\n  [C] Mapping Patterns — API Event Handler:")
    events = [
        {"type": "user_signup", "user": "maya@example.com", "plan": "pro"},
        {"type": "user_signup", "user": "liam@example.com"},
        {"type": "payment", "amount": 250.0, "status": "failed"},
        {"type": "payment", "amount": 49.0, "status": "succeeded"},
        {"type": "heartbeat"},
    ]
    for event in events:
        print(f"    {handle_api_event(event)}")


def main() -> None:
    conditionals_demo()
    for_loops_demo()
    while_loops_demo()
    loop_control_and_else_demo()
    match_case_demo()


if __name__ == "__main__":
    main()
