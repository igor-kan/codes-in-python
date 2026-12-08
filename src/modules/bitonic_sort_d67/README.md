# Iterative Bitonic Sorting Network (`bitonic_sort_d67`)

> Category: **Sorting and Networks** | Language: **Python 3.11+**

## Overview

Sorts a list by padding it to a power of two with a maximal sentinel, building ascending and descending bitonic subsequences, and merging them through compare-exchange levels.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N log^2 N) compare-exchange network levels over padded power-of-two size` |
| **Space Complexity** | `O(N) padded working array and recursion stack` |

## Mathematical & Safety Invariants

- The produced sequence is a sorted permutation of the input multiset.
- Padding sentinels are strictly larger than every real value and are truncated away.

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
