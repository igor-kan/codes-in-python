# Egg Dropping Coverable-Floor Recurrence (`egg_dropping_dp_d69`)

> Category: **Dynamic Programming** | Language: **Python 3.11+**

## Overview

Computes the minimum worst-case drop trials for an egg-and-floor threshold search by growing a rolling table of how many floors each egg count can certify with increasing trials.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(E * T) incremental coverable-floor table for minimal trials T` |
| **Space Complexity** | `O(E) rolling coverable-floor vector across eggs` |

## Mathematical & Safety Invariants

- The reported trial count is the smallest whose floor capacity reaches the target.
- One egg requires exactly as many trials as floors, matching the linear worst case.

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
