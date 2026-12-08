# Median-of-Medians Deterministic Selection (`median_of_medians_d67`)

> Category: **Selection and Order Statistics** | Language: **Python 3.11+**

## Overview

Selects the k-th smallest element with a deterministic median-of-medians pivot so the running time stays linear even on adversarial input orders.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N) worst-case deterministic pivot selection with groups of five` |
| **Space Complexity** | `O(N) working array and recursion stack` |

## Mathematical & Safety Invariants

- The reported value equals the sorted array entry at index k.
- Every selection leaves all larger and smaller ranks correctly separated.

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
