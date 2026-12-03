# Patience Sorting Longest Increasing Subsequence (`patience_lis_py_d65`)

> Category: **Dynamic Programming** | Language: **Python 3.11+**

## Overview

Computes the length and one witness of a longest strictly increasing subsequence with the patience sorting tails array and binary search, then reconstructs the indices through stored predecessors.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N log N) tails update plus linear reconstruction` |
| **Space Complexity** | `O(N) tails, indices, and predecessor arrays` |

## Mathematical & Safety Invariants

- The reported witness is a strictly increasing subsequence of the input.
- Its length equals the minimum number of non-increasing piles needed for the input.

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
