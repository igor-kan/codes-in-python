# Succinct Bitvector with Packed Rank and Select (`succinct_rank_select_py_d63`)

> Category: **Succinct Structures** | Language: **Python 3.11+**

## Overview

Packs a bitvector into 64-bit words and answers rank-one, rank-zero, select-one, and select-zero queries using per-word population prefixes and binary search.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(1) rank via word prefix counts and O(log n) select` |
| **Space Complexity** | `O(n / 64) 64-bit words plus prefix counters` |

## Mathematical & Safety Invariants

- Select followed by rank returns the original set-bit position.
- One-rank plus zero-rank at any position equals that position.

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
