"""
Topic: Function Parameters & Arguments in Python
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Covers ALL Python parameter types:
1. Positional & keyword arguments
2. Default parameter values (+ the mutable default argument trap!)
3. Arbitrary positional arguments (*args)
4. Arbitrary keyword arguments (**kwargs)
5. Positional-only (/) and keyword-only (*) parameters
6. Unpacking sequences (*) and dicts (**) at call sites
7. Full signature ordering rule

Run:
    python3 04_functions/parameters_guide.py
"""


def print_section(title: str) -> None:
    print(f"\n{'=' * 62}\n  {title}\n{'=' * 62}")


# ----------------------------------------------------------------------
# 1. Positional, Keyword & Default Parameters
# ----------------------------------------------------------------------
def send_notification(
    recipient: str,
    message: str,
    channel: str = "email",
    priority: str = "normal",
) -> str:
    return f"[{priority.upper()}] via {channel.upper()} -> {recipient}: {message}"


# ----------------------------------------------------------------------
# 2. The Mutable Default Argument Trap (BIG Interview Question!)
# ----------------------------------------------------------------------
def add_item_bad(item: str, bucket: list[str] = []) -> list[str]:  # noqa: B006
    """BUG: the same default list is reused across every call!"""
    bucket.append(item)
    return bucket


def add_item_good(item: str, bucket: list[str] | None = None) -> list[str]:
    """FIX: default to None and create a fresh list inside the function."""
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


# ----------------------------------------------------------------------
# 3. *args — Flexible Number of Positional Arguments
# ----------------------------------------------------------------------
def summarize_scores(*scores: float) -> dict[str, float]:
    """Accept any number of numeric scores and return summary stats."""
    if not scores:
        return {"count": 0, "total": 0.0, "average": 0.0}
    return {
        "count": len(scores),
        "total": sum(scores),
        "average": round(sum(scores) / len(scores), 2),
    }


# ----------------------------------------------------------------------
# 4. **kwargs — Flexible Keyword Arguments (API / Profile Builder)
# ----------------------------------------------------------------------
def build_api_url(base_url: str, endpoint: str, **query_params: str | int | bool) -> str:
    """Build a URL cleanly from arbitrary query parameters."""
    url = f"{base_url.rstrip('/')}/{endpoint.lstrip('/')}"
    if not query_params:
        return url
    query_string = "&".join(f"{k}={v}" for k, v in query_params.items())
    return f"{url}?{query_string}"


# ----------------------------------------------------------------------
# 5. Positional-Only (/) and Keyword-Only (*) Parameters
# ----------------------------------------------------------------------
def format_price(amount: float, /, *, currency: str = "USD", decimals: int = 2) -> str:
    """
    - `amount`   must be passed positionally (before `/`)
    - `currency` & `decimals` must be passed by keyword (after `*`)
    """
    symbols = {"USD": "$", "INR": "₹", "EUR": "€", "GBP": "£"}
    sym = symbols.get(currency, f"{currency} ")
    return f"{sym}{amount:,.{decimals}f}"


# ----------------------------------------------------------------------
# 6. Full Signature Ordering Rule
# ----------------------------------------------------------------------
def full_signature_demo(
    pos_only: str,
    /,
    standard: str = "default",
    *args: str,
    kw_only: bool = False,
    **kwargs: object,
) -> dict[str, object]:
    """Demonstrates exact order: (pos_only, /, normal, *args, kw_only, **kwargs)."""
    return {
        "pos_only": pos_only,
        "standard": standard,
        "args": args,
        "kw_only": kw_only,
        "kwargs": kwargs,
    }


def main() -> None:
    print_section("1. POSITIONAL, KEYWORD & DEFAULT ARGUMENTS")
    print(" ", send_notification("maya@example.com", "Welcome!"))
    print(" ", send_notification("liam@example.com", "OTP: 4829", priority="high", channel="sms"))

    print_section("2. MUTABLE DEFAULT ARGUMENT TRAP (AVOID list=[]!)")
    print("  BAD call 1  :", add_item_bad("apple"))
    print("  BAD call 2  :", add_item_bad("banana"), " <-- leaked 'apple'!")
    print("  GOOD call 1 :", add_item_good("apple"))
    print("  GOOD call 2 :", add_item_good("banana"), " <-- clean fresh list")

    print_section("3. *args — FLEXIBLE POSITIONAL ARGUMENTS")
    print("  Scores (85, 92, 78, 95) :", summarize_scores(85, 92, 78, 95))
    # Unpacking a list directly into *args
    quiz_scores = [70, 88, 91]
    print("  Unpacked *quiz_scores   :", summarize_scores(*quiz_scores))

    print_section("4. **kwargs — API URL QUERY BUILDER")
    print(" ", build_api_url("https://api.example.com", "/users", page=2, limit=20, active=True))
    filters = {"category": "python", "level": "beginner"}
    print(" ", build_api_url("https://api.example.com", "courses", **filters))

    print_section("5. POSITIONAL-ONLY (/) & KEYWORD-ONLY (*)")
    print("  USD :", format_price(1299.5, currency="USD"))
    print("  INR :", format_price(99500, currency="INR", decimals=0))
    print("  EUR :", format_price(49.99, currency="EUR"))

    print_section("6. FULL SIGNATURE ORDERING DEMO")
    result = full_signature_demo(
        "must_be_pos",
        "either_way",
        "extra1",
        "extra2",
        kw_only=True,
        env="prod",
        retries=3,
    )
    for key, val in result.items():
        print(f"  {key:<10}: {val}")


if __name__ == "__main__":
    main()
