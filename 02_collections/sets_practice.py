"""
Topic: Python Collections — Sets & Frozensets (Unordered, Unique, Fast Lookup)
Companion Notes: https://my-interview-learning.vercel.app/learn/python/python-001-intro

Practical Examples Included:
1. Creating sets, deduplicating lists & the empty `{}` gotcha
2. Adding and safely removing elements (remove vs discard)
3. Set algebra: Union, Intersection, Difference, Symmetric Difference
4. Relationship checks (subset, superset, disjoint) & set comprehensions
5. Immutable `frozenset` as a dictionary key
6. Practical: Resume vs Job Description Skill Matcher

Run:
    python3 02_collections/sets_practice.py
"""


def print_section(title: str) -> None:
    print(f"\n{'=' * 60}\n  {title}\n{'=' * 60}")


def basics_and_deduplication_demo() -> None:
    print_section("1. CREATION, DEDUPLICATION & EMPTY SET GOTCHA")
    empty_dict = {}       # creates a dict, NOT a set!
    empty_set = set()     # correct way to create an empty set
    print(f"{{}} type             : {type(empty_dict).__name__}")
    print(f"set() type          : {type(empty_set).__name__}")

    # Removing duplicates while preserving original order (common interview trick)
    raw_tags = ["python", "java", "python", "sql", "docker", "java", "git"]
    unique_set = set(raw_tags)
    ordered_unique = list(dict.fromkeys(raw_tags))
    print(f"Raw tags            : {raw_tags}")
    print(f"As set (unique)     : {sorted(unique_set)}")
    print(f"Unique (order kept) : {ordered_unique}")

    # Adding & removing
    active_users = {"alice", "bob", "charlie"}
    active_users.add("diana")
    active_users.update(["eve", "bob"])    # 'bob' duplicate ignored
    active_users.discard("nonexistent")    # safe: NO error if missing
    active_users.remove("charlie")         # raises KeyError if missing
    print(f"Active users        : {sorted(active_users)}")


def set_algebra_demo() -> None:
    print_section("2. COURSE ENROLLMENT — SET OPERATIONS")
    python_course = {"Aarav", "Maya", "Liam", "Diya", "Noah"}
    java_course = {"Maya", "Noah", "Zara", "Ethan", "Liam"}

    print(f"Python students     : {sorted(python_course)}")
    print(f"Java students       : {sorted(java_course)}")
    print(f"Union        (A | B): {sorted(python_course | java_course)}")
    print(f"Intersection (A & B): {sorted(python_course & java_course)}")
    print(f"Only Python  (A - B): {sorted(python_course - java_course)}")
    print(f"Only Java    (B - A): {sorted(java_course - python_course)}")
    print(f"Only One     (A ^ B): {sorted(python_course ^ java_course)}")

    # Relationship checks
    scholarship_group = {"Aarav", "Diya"}
    rust_course = {"Kabir", "Sia"}
    print(f"\nIs scholarship ⊆ Python?    : {scholarship_group.issubset(python_course)}")
    print(f"Is Python ⊇ scholarship?    : {python_course.issuperset(scholarship_group)}")
    print(f"Python & Rust disjoint?     : {python_course.isdisjoint(rust_course)}")


def comprehension_and_frozenset_demo() -> None:
    print_section("3. SET COMPREHENSIONS & FROZENSET")
    sentence = "Learning Python makes writing clean Python code enjoyable"
    long_words = {word.lower() for word in sentence.split() if len(word) >= 6}
    print(f"Unique words >= 6   : {sorted(long_words)}")

    # frozenset is immutable -> can be used as a dict key!
    role_permissions = {
        frozenset({"read"}): "Viewer",
        frozenset({"read", "write"}): "Editor",
        frozenset({"read", "write", "delete"}): "Admin",
    }
    user_perms = frozenset({"write", "read"})
    print(f"Permissions {set(user_perms)} -> Role: {role_permissions[user_perms]}")


def job_skill_matcher_demo() -> None:
    print_section("4. PRACTICAL: RESUME vs JOB DESCRIPTION MATCHER")
    required_skills = {"python", "sql", "git", "rest api", "docker", "testing"}
    candidate_skills = {"python", "java", "sql", "git", "docker", "linux"}

    matched = required_skills & candidate_skills
    missing = required_skills - candidate_skills
    bonus = candidate_skills - required_skills
    match_pct = (len(matched) / len(required_skills)) * 100

    print(f"  Required Skills     : {', '.join(sorted(required_skills))}")
    print(f"  Candidate Skills    : {', '.join(sorted(candidate_skills))}")
    print("  " + "-" * 54)
    print(f"  Matched ({len(matched)}/{len(required_skills)})       : {', '.join(sorted(matched))}")
    print(f"  Missing to Learn    : {', '.join(sorted(missing))}")
    print(f"  Bonus Skills        : {', '.join(sorted(bonus))}")
    print(f"  Overall Match Score : {match_pct:.1f}%")


def main() -> None:
    basics_and_deduplication_demo()
    set_algebra_demo()
    comprehension_and_frozenset_demo()
    job_skill_matcher_demo()


if __name__ == "__main__":
    main()
