# Kaprekar 6174 Routine Analyzer (`kaprekar_routine_d71`)

> Category: **Number Theory** | Language: **Python 3.11+**

## Overview

Iterates the four-digit Kaprekar map by sorting each value into descending and ascending digit arrangements, subtracting to obtain the next value, and recording the full path until the fixed point 6174 is reached while rejecting repdigits that collapse to zero.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(s) iterations of four-digit sorting where convergence stays within seven steps` |
| **Space Complexity** | `O(s) stored path values for the s recorded states` |

## Mathematical & Safety Invariants

- Every accepted non-repdigit path terminates at exactly 6174 within seven steps.
- The reported step count equals the number of stored path elements minus one.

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
