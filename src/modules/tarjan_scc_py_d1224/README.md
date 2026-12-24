# Kosaraju Two-Pass Strongly Connected Components Finder (`tarjan_scc_py_d1224`)

> Category: **Graph Algorithms** | Language: **Python 3.11+**

## Overview

Partitions directed graphs into strongly connected components using iterative/recursive post-order stacks.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(V + E) finish-order + transpose DFS` |
| **Space Complexity** | `O(V + E)` |

## Mathematical & Safety Invariants

- Cycles collapse cleanly to one SCC while DAGs yield V singleton SCCs.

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
