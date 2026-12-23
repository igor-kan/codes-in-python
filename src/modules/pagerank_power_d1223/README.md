# Damped Power-Iteration PageRank with Dangling Mass Redistribution (`pagerank_power_d1223`)

> Category: **Graph Centrality** | Language: **Python 3.11+**

## Overview

Computes stationary random-walk PageRank probability distribution over directed graphs properly redistributing dangling-node mass.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(I * (V + E)) stochastic power iteration` |
| **Space Complexity** | `O(V)` |

## Mathematical & Safety Invariants

- Stationary rank probabilities remain non-negative and sum to 1.0.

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
