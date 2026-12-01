# Randomized Skip List Ordered Map (`skip_list_py_d64`)

> Category: **Probabilistic Structures** | Language: **Python 3.11+**

## Overview

Implements a skip list ordered map with geometric random tower heights and a deterministic seed, supporting search, insert, delete, and ordered iteration with expected logarithmic time.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(log N) expected search, insert, and delete` |
| **Space Complexity** | `O(N) expected forward-pointer storage` |

## Mathematical & Safety Invariants

- Sequential iteration yields keys in ascending order.
- Every stored key retrieves exactly its most recently written value.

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
