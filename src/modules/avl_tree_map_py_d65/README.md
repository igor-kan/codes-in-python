# AVL Self-Balancing Ordered Map (`avl_tree_map_py_d65`)

> Category: **Balanced Trees** | Language: **Python 3.11+**

## Overview

Implements an ordered map as an AVL tree that restores the height-balance invariant after every insertion using single and double rotations, giving logarithmic lookup and ordered in-order key enumeration.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(log N) search, insert, and update via height-balanced rotations` |
| **Space Complexity** | `O(N) node storage with one height field per node` |

## Mathematical & Safety Invariants

- Every node's left and right subtree heights differ by at most one.
- In-order traversal always returns keys in strictly ascending order.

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
