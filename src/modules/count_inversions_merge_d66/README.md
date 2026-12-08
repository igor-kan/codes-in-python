# Merge-Sort Inversion Counter (`count_inversions_merge_d66`)

> Category: **Sorting and Divide and Conquer** | Language: **Python 3.11+**

## Overview

Counts out-of-order pairs with a stable merge sort that adds the remaining left-half size whenever a right value is emitted early, while also returning the sorted sequence.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N log N) stable merge with cross-half inversion accounting` |
| **Space Complexity** | `O(N) merged buffers across the recursion` |

## Mathematical & Safety Invariants

- The inversion count matches pairwise comparisons on small inputs.
- The returned sequence is a sorted permutation of the input multiset.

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
