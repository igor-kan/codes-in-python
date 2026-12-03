# Two-Dimensional Fenwick Tree Rectangle Sums (`fenwick_2d_py_d65`)

> Category: **Range Structures** | Language: **Python 3.11+**

## Overview

Maintains a dense integer matrix under point assignment and point deltas with a two-dimensional Fenwick tree, answering half-open rectangle sums by inclusion-exclusion over four prefix queries.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(log R log C) point update, set, and rectangle sum` |
| **Space Complexity** | `O(R * C) aggregated binary-indexed tree` |

## Mathematical & Safety Invariants

- Every rectangle query equals the exact sum of the current matrix cells.
- Prefix queries only combine indices within the declared dimensions.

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
