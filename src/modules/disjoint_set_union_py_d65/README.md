# Union-Find Disjoint Set with Path Compression (`disjoint_set_union_py_d65`)

> Category: **Set Structures** | Language: **Python 3.11+**

## Overview

Tracks a partition of elements under union operations with union by rank and iterative path compression, exposing connectivity, component counts, and grouped members.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(alpha(N)) amortized find and union via rank and path compression` |
| **Space Complexity** | `O(N) parent and rank arrays` |

## Mathematical & Safety Invariants

- Each union that merges two components decreases the component count by exactly one.
- Every element always belongs to exactly one reported component.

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
