# Burrows-Wheeler Transform with Inversion (`burrows_wheeler_py_d64`)

> Category: **Transforms** | Language: **Python 3.11+**

## Overview

Computes the Burrows-Wheeler transform by sorting all cyclic rotations of a string and reading the last column, then inverts it with the standard last-to-first occurrence mapping and a stored primary row index.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n^2 log n) rotation sort for a length n string` |
| **Space Complexity** | `O(n^2) rotation strings during construction` |

## Mathematical & Safety Invariants

- Inverting the transform reproduces the original string exactly.
- The transformed string and the original always share the same length.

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
