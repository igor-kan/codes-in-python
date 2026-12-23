# Natural Cubic Spline C2-Continuous Piecewise Interpolator (`cubic_spline_py_d1223`)

> Category: **Interpolation** | Language: **Python 3.11+**

## Overview

Fits natural cubic splines (S''(x_0) = S''(x_n) = 0) across strictly increasing knots guaranteeing exact knot interpolation and C2 continuity.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N) tridiagonal natural spline solve + O(log N) eval` |
| **Space Complexity** | `O(N)` |

## Mathematical & Safety Invariants

- Reproduces all knot ordinates and exact linear/quadratic functions.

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
