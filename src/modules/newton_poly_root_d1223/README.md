# Horner-Evaluated Newton-Raphson Real Polynomial Root Finder (`newton_poly_root_d1223`)

> Category: **Numerical Analysis** | Language: **Python 3.11+**

## Overview

Computes real roots of arbitrary degree polynomials using fused Horner evaluation for both value and derivative.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(I * D) simultaneous Horner P(x) and P'(x) evaluation` |
| **Space Complexity** | `O(1)` |

## Mathematical & Safety Invariants

- Satisfies |P(root)| < 1e-10 on converging smooth guesses.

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
