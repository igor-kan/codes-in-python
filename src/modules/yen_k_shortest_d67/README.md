# Yen K-Shortest Loopless Paths (`yen_k_shortest_d67`)

> Category: **Graph Paths and Optimization** | Language: **Python 3.11+**

## Overview

Enumerates the K lowest-cost loopless source-to-target paths by deriving spur candidates from each previously accepted shortest path and combining them with Dijkstra searches over banned edges.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(K * N * (E log V)) Dijkstra spur searches with candidate deduplication` |
| **Space Complexity** | `O(K * N + E) path prefix and candidate storage` |

## Mathematical & Safety Invariants

- Reported paths are simple and appear in nondecreasing total cost.
- The candidate spur search never reuses an edge that would duplicate an accepted path prefix.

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
