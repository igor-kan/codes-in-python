# O(1) Bounded LRU Cache Built on OrderedDict (`lru_ordered_py_d1224`)

> Category: **Caching & Eviction** | Language: **Python 3.11+**

## Overview

Provides a minimal zero-dependency LRU cache using collections.OrderedDict with hit/miss counter tracking.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(1) get/put with move_to_end eviction` |
| **Space Complexity** | `O(C)` |

## Mathematical & Safety Invariants

- Evicts oldest untouched key strictly when capacity is exceeded.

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
