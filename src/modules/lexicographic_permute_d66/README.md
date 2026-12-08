# Lexicographic Permutation Engine (`lexicographic_permute_d66`)

> Category: **Combinatorics** | Language: **Python 3.11+**

## Overview

Produces the immediate successor of a permutation under lexicographic order, selects the k-th permutation of a range by factorial block decomposition, and computes the rank of a distinct permutation.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N) next-permutation pivot scan and O(N^2) k-th selection` |
| **Space Complexity** | `O(N) item list and factorial blocks` |

## Mathematical & Safety Invariants

- Successor generation visits every permutation exactly once before wrapping.
- The k-th permutation and the rank function are mutual inverses.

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
