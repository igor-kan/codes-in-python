# Boyer-Moore-Horspool Substring Search (`boyer_moore_horspool_d66`)

> Category: **String Algorithms** | Language: **Python 3.11+**

## Overview

Precomputes a bad-character shift table from the pattern tail and slides the window over the text, reporting every aligned occurrence while skipping ahead on mismatch.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N * M) worst case with average O(N / M) aligned skips` |
| **Space Complexity** | `O(Sigma) bad-character shift table` |

## Mathematical & Safety Invariants

- Every reported position is an exact pattern occurrence.
- Each mismatch shifts the window by at least one character.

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
