# Fixed-Width Log-Probability Beam Search Sequence Decoder (`beam_search_seq_d1223`)

> Category: **Probabilistic Search** | Language: **Python 3.11+**

## Overview

Retains the top-B highest cumulative log-probability token prefixes at every decoding step over transition matrices.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(T * B * V log(B * V)) top-K frontier pruning` |
| **Space Complexity** | `O(B * T)` |

## Mathematical & Safety Invariants

- Best decoded hypothesis achieves log-prob >= every other retained beam.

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
