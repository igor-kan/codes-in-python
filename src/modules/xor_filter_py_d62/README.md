# Three-Way XOR Fingerprint Membership Filter (`xor_filter_py_d62`)

> Category: **Probabilistic Filters** | Language: **Python 3.11+**

## Overview

Builds a static approximate-membership filter by peeling a 3-uniform hypergraph of buckets and solving each remaining cell as a fingerprint XOR constraint.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(1) three-hash lookup after O(n) peeling construction` |
| **Space Complexity** | `O(1.23n) fingerprint slots` |

## Mathematical & Safety Invariants

- Every inserted key is always reported present.
- Lookup for any key examines exactly three table cells.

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
