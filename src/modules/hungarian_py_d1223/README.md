# Kuhn-Munkres Hungarian Minimum-Cost Assignment Solver (`hungarian_py_d1223`)

> Category: **Combinatorial Optimization** | Language: **Python 3.11+**

## Overview

Computes the globally minimum-cost perfect matching over square cost matrices via dual row/column potentials.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N^3) dual potential slack relaxation` |
| **Space Complexity** | `O(N^2)` |

## Mathematical & Safety Invariants

- Assigned column vector is a strict permutation achieving optimal cost.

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
