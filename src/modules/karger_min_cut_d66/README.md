# Karger Randomized Global Minimum Cut (`karger_min_cut_d66`)

> Category: **Randomized Algorithms** | Language: **Python 3.11+**

## Overview

Finds the global minimum edge cut of an undirected multigraph with Karger's randomized edge-contraction scheme, repeating seeded trials until the smallest discovered cut is returned.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(T * N^3) contraction trials for T repetitions on N vertices` |
| **Space Complexity** | `O(N^2) weight matrix copied per contraction trial` |

## Mathematical & Safety Invariants

- The reported cut never exceeds the true global minimum cut.
- Repeating enough seeded trials returns exactly the global minimum.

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
