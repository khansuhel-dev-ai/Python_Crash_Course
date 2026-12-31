"""
Topic: Recursive Functions (Base Case, Call Stack, Memoization & Trees)
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Practical Examples Included:
1. Factorial with visual call stack trace
2. Fibonacci: naive recursion vs memoized (@lru_cache) call count comparison
3. String reversal & palindrome check
4. Practical #1: Flattening a deeply nested dictionary (JSON-like config)
5. Practical #2: Calculating total size & pretty-printing a folder tree
6. Practical #3: Recursive binary search

Run:
    python3 04_functions/recursive_functions.py
"""

from functools import lru_cache
import sys


def print_section(title: str) -> None:
    print(f"\n{'=' * 62}\n  {title}\n{'=' * 62}")


# ----------------------------------------------------------------------
# 1. Factorial with Trace (Visualizing the Call Stack)
# ----------------------------------------------------------------------
def factorial_trace(n: int, depth: int = 0) -> int:
    """Compute n! while showing recursive descent and return values."""
    indent = "  " * depth
    print(f"  {indent}-> factorial({n})")
    if n <= 1:  # Base case stops recursion
        print(f"  {indent}<- returns 1 (base case)")
        return 1
    result = n * factorial_trace(n - 1, depth + 1)  # Recursive step
    print(f"  {indent}<- returns {result}")
    return result


# ----------------------------------------------------------------------
# 2. Fibonacci: Naive vs Memoized (@lru_cache)
# ----------------------------------------------------------------------
naive_calls = 0


def fib_naive(n: int) -> int:
    global naive_calls
    naive_calls += 1
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


memo_calls = 0


@lru_cache(maxsize=None)
def fib_memo(n: int) -> int:
    global memo_calls
    memo_calls += 1
    if n <= 1:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


# ----------------------------------------------------------------------
# 3. Palindrome Check
# ----------------------------------------------------------------------
def is_palindrome(text: str) -> bool:
    """Recursively check whether alphanumeric chars read same forward & backward."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())

    def helper(s: str) -> bool:
        if len(s) <= 1:
            return True
        if s[0] != s[-1]:
            return False
        return helper(s[1:-1])

    return helper(cleaned)


# ----------------------------------------------------------------------
# 4. Practical: Flatten a Nested Dictionary (Config / JSON)
# ----------------------------------------------------------------------
def flatten_dict(data: dict, parent_key: str = "", sep: str = ".") -> dict[str, object]:
    """Convert nested dicts into flat dot-notation keys."""
    flat: dict[str, object] = {}
    for key, value in data.items():
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(value, dict):
            flat.update(flatten_dict(value, new_key, sep=sep))
        else:
            flat[new_key] = value
    return flat


# ----------------------------------------------------------------------
# 5. Practical: Folder Tree Printer & Size Calculator
# ----------------------------------------------------------------------
def calculate_folder_size(node: dict | int, name: str = "root", prefix: str = "") -> int:
    """Recursively print a simulated directory tree and sum file sizes (KB)."""
    if isinstance(node, int):
        print(f"  {prefix}├── {name} ({node} KB)")
        return node

    print(f"  {prefix}└── {name}/")
    total = 0
    for child_name, child_val in node.items():
        total += calculate_folder_size(child_val, child_name, prefix + "    ")
    return total


# ----------------------------------------------------------------------
# 6. Practical: Recursive Binary Search (O(log n))
# ----------------------------------------------------------------------
def binary_search(arr: list[int], target: int, low: int = 0, high: int | None = None) -> int:
    """Return index of target in sorted list, or -1 if not found."""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1

    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)


def main() -> None:
    print_section("1. FACTORIAL CALL STACK TRACE (4!)")
    ans = factorial_trace(4)
    print(f"\n  Result: 4! = {ans}  (Python recursion limit: {sys.getrecursionlimit()})")

    print_section("2. FIBONACCI(25): NAIVE vs MEMOIZED (@lru_cache)")
    n = 25
    val_naive = fib_naive(n)
    val_memo = fib_memo(n)
    print(f"  Naive    fib({n}) = {val_naive}  | Recursive calls: {naive_calls:,}")
    print(f"  Memoized fib({n}) = {val_memo}  | Recursive calls: {memo_calls:,}")

    print_section("3. RECURSIVE PALINDROME CHECKER")
    phrases = ["RaceCar", "A man, a plan, a canal: Panama", "Python"]
    for phrase in phrases:
        print(f"  '{phrase}' -> {is_palindrome(phrase)}")

    print_section("4. PRACTICAL: FLATTEN NESTED JSON / APP CONFIG")
    config = {
        "app": {"name": "InterviewLearning", "debug": False},
        "database": {"host": "localhost", "port": 5432, "auth": {"ssl": True}},
    }
    for k, v in flatten_dict(config).items():
        print(f"  {k:<24} = {v}")

    print_section("5. PRACTICAL: SIMULATED FOLDER TREE & TOTAL SIZE")
    project_tree = {
        "src": {"app.py": 18, "utils.py": 7, "routes": {"auth.py": 12, "learn.py": 25}},
        "tests": {"test_app.py": 9},
        "README.md": 4,
    }
    total_kb = calculate_folder_size(project_tree, name="my_project")
    print(f"\n  Total Project Size: {total_kb} KB")

    print_section("6. PRACTICAL: RECURSIVE BINARY SEARCH")
    sorted_ids = [101, 204, 309, 412, 518, 623, 740, 888]
    for target in [518, 999]:
        idx = binary_search(sorted_ids, target)
        status = f"found at index {idx}" if idx != -1 else "not found"
        print(f"  Search {target} in {sorted_ids} -> {status}")


if __name__ == "__main__":
    main()
