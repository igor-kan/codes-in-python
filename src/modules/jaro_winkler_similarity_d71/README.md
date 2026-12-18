# Jaro-Winkler Similarity Scorer (`jaro_winkler_similarity_d71`)

> Category: **String Metrics** | Language: **Python 3.11+**

## Overview

Measures string similarity by counting window-matched characters, halving the ordering mismatches into transpositions, and forming the Jaro average before applying the Winkler common-prefix boost only when the base score exceeds seven tenths.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(|A| * |B|) bounded-window matching between two strings of lengths |A| and |B|` |
| **Space Complexity** | `O(|A| + |B|) match-mark arrays plus four prefix characters` |

## Mathematical & Safety Invariants

- Every similarity score stays within the closed interval from zero to one.
- The Winkler score is never below the base Jaro score for the same pair of strings.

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
