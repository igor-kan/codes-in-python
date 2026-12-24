# Adaptive Recursive Simpson Quadrature Integrator (`simpson_adapt_py_d1224`)

> Category: **Numerical Quadrature** | Language: **Python 3.11+**

## Overview

Adaptively subdivides integration intervals until adjacent Simpson estimates agree within tolerance.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(subintervals) local error bisection with Richardson 1/15 bound` |
| **Space Complexity** | `O(depth)` |

## Mathematical & Safety Invariants

- Matches exact definite integrals of oscillatory and polynomial functions.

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
