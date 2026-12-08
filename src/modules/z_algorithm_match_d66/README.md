# Z-Algorithm Linear Pattern Matcher (`z_algorithm_match_d66`)

> Category: **String Algorithms** | Language: **Python 3.11+**

## Overview

Concatenates the pattern with the text under a sentinel and computes Z values to report every occurrence of the pattern in one linear pass without backtracking.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N + M) linear Z-box scan over the concatenated string` |
| **Space Complexity** | `O(N + M) Z array and concatenated buffer` |

## Mathematical & Safety Invariants

- Every reported position makes the pattern equal the text slice there.
- No occurrence is missed because the Z value at its offset is maximal.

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
