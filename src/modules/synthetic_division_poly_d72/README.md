# Synthetic Polynomial Division Analyzer (`synthetic_division_poly_d72`)

> Category: **Algebra** | Language: **Python 3.11+**

## Overview

Divides a descending-order polynomial by a linear binomial x minus r using the synthetic division recurrence, returning the quotient coefficients and remainder while evaluating polynomials by Horner folding.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(d) linear pass over d+1 descending-degree coefficients` |
| **Space Complexity** | `O(d) quotient coefficients stored separately from input` |

## Mathematical & Safety Invariants

- The remainder equals the polynomial evaluated at the divisor root.
- Reconstructing with the divisor and remainder matches the original polynomial at probe points.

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
