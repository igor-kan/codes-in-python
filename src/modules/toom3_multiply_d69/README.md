# Toom-3 Five-Point Big Integer Multiplication (`toom3_multiply_d69`)

> Category: **Arithmetic Algorithms** | Language: **Python 3.11+**

## Overview

Multiplies signed integers by splitting both operands into three limbs, evaluating the product polynomial at five points, and reconstructing coefficients through exact integer interpolation so only five smaller products are needed per level.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N^log_3(5)) recursive three-way limb split with five subproducts` |
| **Space Complexity** | `O(log_3 N) recursion depth on the operand chunk stack` |

## Mathematical & Safety Invariants

- The reconstructed product equals the exact mathematical product of both signed operands.
- Splitting at the base threshold guarantees each recursive call strictly shrinks the limb width.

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
