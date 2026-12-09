# Booth Radix-2 Signed Multiplier (`booth_multiply_d68`)

> Category: **Arithmetic Algorithms** | Language: **Python 3.11+**

## Overview

Multiplies two signed integers by recoding multiplier bit pairs into add, subtract, or skip actions so runs of equal bits collapse into a single partial-product update.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(B) multiplier-bit recoding with one add or subtract per transition` |
| **Space Complexity** | `O(1) running accumulator over the bit window` |

## Mathematical & Safety Invariants

- The recoded accumulator equals the exact mathematical product of both operands.
- Each bit transition contributes exactly one signed partial-product operation.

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
