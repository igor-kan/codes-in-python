# Matrix Chain Multiplication Interval DP (`matrix_chain_dp_py_d65`)

> Category: **Dynamic Programming** | Language: **Python 3.11+**

## Overview

Chooses the minimum scalar-multiplication order for a chain of matrices with the interval dynamic program, recording optimal split indices and reconstructing a fully parenthesized multiplication order.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N^3) interval dynamic program over split points` |
| **Space Complexity** | `O(N^2) cost and split tables` |

## Mathematical & Safety Invariants

- The optimal cost matches exhaustive split enumeration on small chains.
- Every recorded split index lies strictly inside its interval.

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
