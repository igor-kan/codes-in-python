# Lazy-Propagation Segment Tree Range Aggregator (`segment_tree_lazy_py_d64`)

> Category: **Range Structures** | Language: **Python 3.11+**

## Overview

Maintains an array under range addition and range sum queries with a power-of-two segment tree and lazy propagation, pushing pending additions only when a query or update partially covers a node.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(log N) range add and range sum` |
| **Space Complexity** | `O(N) tree and lazy arrays` |

## Mathematical & Safety Invariants

- Range sums always match the underlying array after every update.
- Lazy values are cleared once pushed to children.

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
