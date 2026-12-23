# Saddleback Staircase Sorted Matrix Search (`saddleback_matrix_search_d73`)

> Category: **Matrix Search** | Language: **Python 3.11+**

## Overview

Searches a matrix whose rows and columns are each sorted in nondecreasing order by starting at the top-right corner and discarding one row or column on every probe until the target is found or the cursor leaves the matrix.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(m + n) staircase walk over m rows and n columns` |
| **Space Complexity** | `O(1) auxiliary space using two cursor indices` |

## Mathematical & Safety Invariants

- A reported position always stores the requested target value.
- The number of probes never exceeds the sum of the matrix dimensions.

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
