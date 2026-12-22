# Partial-Pivot LU Decomposition Determinant Solver (`lu_pivot_determinant_d72`)

> Category: **Linear Algebra** | Language: **Python 3.11+**

## Overview

Factors a square matrix into lower and upper triangular factors with partial pivoting by row swaps, derives the determinant from the swap parity and upper diagonal product, and solves linear systems by forward and backward substitution.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n^3) row-elimination decomposition over an n-by-n matrix` |
| **Space Complexity** | `O(n^2) storage for lower and upper triangular factors` |

## Mathematical & Safety Invariants

- The determinant matches the signed permutation expansion for small integer matrices.
- Solving with a valid factorization yields residuals near zero for every right-hand-side equation.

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
