# LRU-K Bounded Cache with Correlated Reference (`lru_k_cache_py_d64`)

> Category: **Caches** | Language: **Python 3.11+**

## Overview

Implements a bounded LRU-K cache that scores each key by its K-th most recent access, evicting keys with fewer than K accesses first and otherwise the least recently referenced key, so short bursts do not displace frequently reused entries.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N) victim selection per eviction, O(1) access` |
| **Space Complexity** | `O(capacity * k) stored access histories` |

## Mathematical & Safety Invariants

- The cache never exceeds its configured capacity.
- Every resident key returns the value most recently written for it.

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
