# Heap-Driven Prim Minimum Spanning Forest (`prim_mst_heap_d73`)

> Category: **Graph Algorithms** | Language: **Python 3.11+**

## Overview

Grows a minimum spanning forest by repeatedly extracting the lightest frontier edge with a binary heap from each unvisited component and recording selected edges together with the total weight and connectivity flag.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(E log E) lazy priority-queue edge selections over E edges` |
| **Space Complexity** | `O(V + E) adjacency lists and heap frontier` |

## Mathematical & Safety Invariants

- Selected edges form an acyclic forest whose total weight equals the Kruskal optimum.
- A connected graph yields exactly one fewer selected edge than its number of vertices.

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
