# Lexicographic Permutation Rank and Unrank (`permutation_rank_d70`)

> Category: **Combinatorics** | Language: **Python 3.11+**

## Overview

Maps a permutation of the integers zero through N-1 to its zero-based position in lexicographic order and inverts the mapping through the factoradic number system, rejecting duplicate, out-of-range, and impossible rank inputs.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N^2) factoradic descent over the remaining element pool` |
| **Space Complexity** | `O(N) element pool plus the produced ranking` |

## Mathematical & Safety Invariants

- Unranking a valid rank reproduces the permutation that produced it.
- Ranking every unranked result returns the exact original rank.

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
