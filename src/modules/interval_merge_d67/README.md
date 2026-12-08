# Overlap Interval Merge Engine (`interval_merge_d67`)

> Category: **Intervals and Sweeping** | Language: **Python 3.11+**

## Overview

Sorts closed intervals by start point and coalesces every overlapping or touching pair into a maximal set of disjoint merged intervals while counting the eliminations.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N log N) endpoint sort plus linear merge scan` |
| **Space Complexity** | `O(N) cleaned and merged interval lists` |

## Mathematical & Safety Invariants

- Merged intervals are sorted and strictly non-overlapping.
- Every input interval is contained in exactly one merged interval.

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
