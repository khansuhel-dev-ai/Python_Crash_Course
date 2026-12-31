# Python Practice & Practical Examples

Hands-on, beginner-to-intermediate Python practice scripts written as companion code for my learning notes website:

> **Companion Notes:** [my-interview-learning.vercel.app — Python Track](https://my-interview-learning.vercel.app/learn/python/python-001-intro)

Each file focuses on a single core concept with practical, real-world examples, clean formatted output, and common interview gotchas explained directly in code.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Topics-4%20Modules-success)

---

## Repository Structure

```text
.
├── 01_basics/
│   └── variables_datatypes_operators.py
├── 02_collections/
│   ├── lists_practice.py
│   ├── tuples_practice.py
│   ├── sets_practice.py
│   └── dictionaries_practice.py
├── 03_control_flow/
│   └── control_structures_loops_match.py
├── 04_functions/
│   ├── normal_functions.py
│   ├── parameters_guide.py
│   ├── recursive_functions.py
│   └── lambda_functions.py
└── README.md
```

---

## Modules & Practical Examples

### 01. Basics — Variables, Data Types & Operators
| File | Concepts Covered | Practical Example |
| :--- | :--- | :--- |
| [variables_datatypes_operators.py](01_basics/variables_datatypes_operators.py) | `str`, `int`, `float`, `bool`, `None`, `type()`, casting, f-strings, arithmetic, assignment, comparison, logical, identity (`is`), membership (`in`), bitwise, ternary | **Interactive** Personal Profile, BMI & Monthly Budget Calculator + live Operator Playground |

### 02. Python Collections
| File | Concepts Covered | Practical Example |
| :--- | :--- | :--- |
| [lists_practice.py](02_collections/lists_practice.py) | Indexing, slicing, CRUD methods, `sort` vs `sorted`, shallow vs deep copy, list comprehensions, `enumerate`, `zip` | Shopping Cart, Student Score Stats & Monthly Expense Tracker |
| [tuples_practice.py](02_collections/tuples_practice.py) | Single-element comma gotcha, packing/unpacking, extended `*rest`, immutability nuance, hashable keys, `namedtuple` | GPS Coordinates Map, Order Records & Multi-Value Return Helper |
| [sets_practice.py](02_collections/sets_practice.py) | Deduplication, `{}` vs `set()`, `remove` vs `discard`, union/intersection/difference/symmetric diff, `frozenset` | Course Enrollment Analytics & Resume vs Job Skill Matcher |
| [dictionaries_practice.py](02_collections/dictionaries_practice.py) | `.get()`, merge (`\|`), comprehensions, nested dicts, `defaultdict`, counting & grouping | Word Frequency Counter, Team Grouping & E-Commerce Checkout Invoice |

### 03. Control Flow — Conditions, Loops & Match
| File | Concepts Covered | Practical Example |
| :--- | :--- | :--- |
| [control_structures_loops_match.py](03_control_flow/control_structures_loops_match.py) | `if/elif/else`, chained comparisons, `for`, `while`, `break`/`continue`/`pass`, `for...else`, `match/case` (guards, sequence & dict patterns) | Ticket Pricing, Savings Simulator, PIN Retry, Prime Checker, CLI Router & API Event Handler |

### 04. Functions
| File | Concepts Covered | Practical Example |
| :--- | :--- | :--- |
| [normal_functions.py](04_functions/normal_functions.py) | Docstrings, type hints, early returns, composition, LEGB scope, `nonlocal`, first-class functions | Password Validator, Invoice Generator, Closure Counter & Dispatch Calculator |
| [parameters_guide.py](04_functions/parameters_guide.py) | Positional, keyword, defaults, mutable default trap, `*args`, `**kwargs`, `/`, `*`, argument unpacking | Notification Sender, Score Summarizer, API URL Builder & Currency Formatter |
| [recursive_functions.py](04_functions/recursive_functions.py) | Base case, call stack tracing, `@lru_cache` memoization, nested traversal, binary search | Factorial Trace, Fibonacci Comparison, Config Flattener & Folder Tree Size Calculator |
| [lambda_functions.py](04_functions/lambda_functions.py) | Inline lambdas, `sorted`/`min`/`max` keys, `map`/`filter`/`reduce`, dispatch tables, late-binding gotcha | Product Catalog Sorting, Order Revenue Pipeline & Unit Converter |

---

## How to Run Locally

**Prerequisites:** Python **3.10+** (required for `match`/`case` and modern union type hints `X | Y`).

```bash
# Clone the repository
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

# Run the interactive basics program
python3 01_basics/variables_datatypes_operators.py

# Run any other example
python3 02_collections/dictionaries_practice.py
python3 03_control_flow/control_structures_loops_match.py
python3 04_functions/recursive_functions.py
```

---

## Suggested Learning Path

- [x] Variables, Data Types & Operators (`01_basics/`)
- [x] Collections: List, Tuple, Set, Dictionary (`02_collections/`)
- [x] Control Structures, Loops & `match/case` (`03_control_flow/`)
- [x] Functions: Regular, Parameters, Recursion & Lambda (`04_functions/`)
- [ ] Exception Handling & File I/O
- [ ] Object-Oriented Programming (OOP)
- [ ] Decorators, Generators & Iterators
- [ ] Modules, Virtual Environments & Testing (`pytest`)
