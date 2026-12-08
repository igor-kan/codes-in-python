# Meet-in-the-Middle Subset Sum (`mitm_subset_sum_d66`)

> Category: **Search and Enumeration** | Language: **Python 3.11+**

## Overview

Splits a value list into two halves, enumerates every half sum, and combines the sorted tables to decide whether the target is reachable and to report the achievable sum closest to it.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(2^(N/2) log 2^(N/2)) split, sort, and two-sided scan` |
| **Space Complexity** | `O(2^(N/2)) sum tables for both halves` |

## Mathematical & Safety Invariants

- Existence is reported exactly when some subset sums to the target.
- The closest reported sum is an actually achievable subset sum.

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
