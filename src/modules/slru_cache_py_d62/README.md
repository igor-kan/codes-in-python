# Segmented LRU Probation and Protected Cache (`slru_cache_py_d62`)

> Category: **Cache Replacement** | Language: **Python 3.11+**

## Overview

Splits a bounded cache into probation and protected LRU segments so a single re-reference promotes a key, while protected overflow is demoted and cold probation entries are evicted first.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(1) average get, put, promote, and evict` |
| **Space Complexity** | `O(capacity) ordered dictionaries` |

## Mathematical & Safety Invariants

- The combined segment size never exceeds the configured capacity.
- A key belongs to at most one of the probation and protected segments.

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
