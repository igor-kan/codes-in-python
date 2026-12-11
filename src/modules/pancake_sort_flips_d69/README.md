# Prefix-Reversal Pancake Sorting (`pancake_sort_flips_d69`)

> Category: **Sorting And Permutations** | Language: **Python 3.11+**

## Overview

Sorts a list by only reversing prefixes, repeatedly lifting the current maximum to the front and flipping it into its final slot so the emitted flip sizes drive a real pancake-sort network.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N^2) scan-and-flip passes emitting at most 2N-2 prefix reversals` |
| **Space Complexity** | `O(N) working copy plus the emitted flip sequence` |

## Mathematical & Safety Invariants

- Replaying the emitted prefix reversals on the input reproduces the ascending order.
- Every emitted flip size lies between two and the current active length.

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
