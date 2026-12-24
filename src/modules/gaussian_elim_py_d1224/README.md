# Partial-Pivoting Gaussian Elimination Linear System Solver (`gaussian_elim_py_d1224`)

> Category: **Numerical Linear Algebra** | Language: **Python 3.11+**

## Overview

Solves dense square systems A * x = b cleanly guarding against singular pivots.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N^3) scaled partial pivoting + back substitution` |
| **Space Complexity** | `O(N^2)` |

## Mathematical & Safety Invariants

- Residual max_i |(A*x - b)_i| stays below 1e-10.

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
