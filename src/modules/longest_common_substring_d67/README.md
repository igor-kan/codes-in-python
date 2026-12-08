# Dynamic Longest Common Substring (`longest_common_substring_d67`)

> Category: **String Algorithms** | Language: **Python 3.11+**

## Overview

Finds the longest contiguous substring shared by two input strings with a rolling row DP that tracks the deepest matching suffix ending at each position.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N * M) rolling dynamic-programming row over both strings` |
| **Space Complexity** | `O(M) two DP rows and the best substring slice` |

## Mathematical & Safety Invariants

- The reported text occurs contiguously in both input strings.
- No longer shared contiguous substring exists than the reported length.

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
