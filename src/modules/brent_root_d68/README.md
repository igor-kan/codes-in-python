# Brent Hybrid Root Bracket Solver (`brent_root_d68`)

> Category: **Numerical Root Finding** | Language: **Python 3.11+**

## Overview

Finds a bracketed scalar root by combining inverse quadratic interpolation with bisection fallback so every step keeps the sign change trapped and convergence stays superlinear on smooth functions.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(1) memory bisection and inverse quadratic interpolation with guaranteed bracket shrink` |
| **Space Complexity** | `O(1) scalar state for bracket endpoints and interpolation history` |

## Mathematical & Safety Invariants

- The returned root stays inside the original sign-change bracket.
- The residual at the returned root is at most the requested tolerance.

## Module Architecture

| File | Lifecycle Role |
| :--- | :--- |
| `models.py` | Stage 01 |
| `exceptions.py` | Stage 02 |
| `contract.py` | Stage 03 |
| `core.py` | Stage 04 |
| `validation.py` | Stage 05 |
| `fast_path.py` | Stage 06 |
| `concurrency.py` | Stage 07 |
| `invariants.py` | Stage 08 |
| `test_unit.py` | Stage 09 |
| `test_properties.py` | Stage 10 |
| `benchmark.py` | Stage 11 |
| `README.md` | Stage 12 |

## Verification & Execution Example

```text
python3 -m unittest test_unit.py test_properties.py && python3 benchmark.py
```

---
© 2026 Igor Kan
