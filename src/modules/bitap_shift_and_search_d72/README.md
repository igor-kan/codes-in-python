# Bitap Shift-And Exact Pattern Searcher (`bitap_shift_and_search_d72`)

> Category: **String Matching** | Language: **Python 3.11+**

## Overview

Builds per-character bitmasks for a pattern and scans the text with the Shift-And recurrence to report every overlapping exact match start index in a single pass.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n) character scan over n text characters using big-integer bitmasks` |
| **Space Complexity** | `O(sigma * m) bitmask storage over pattern length m` |

## Mathematical & Safety Invariants

- Every reported start index yields a text slice equal to the pattern.
- Reported positions match a brute-force substring scan for the same pattern and text.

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
