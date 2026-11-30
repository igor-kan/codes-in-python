# Hopscotch Hashing Map with Bitmap Neighborhoods (`hopscotch_map_py_d63`)

> Category: **Hash Tables** | Language: **Python 3.11+**

## Overview

Stores integer keys in an open-addressed table where each home bucket records a hop bitmap of its eight-slot neighborhood and collisions are resolved by relocating entries inside that window.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(1) expected lookup with O(H) linear probing` |
| **Space Complexity** | `O(capacity) key, value, and hop-bitmap arrays` |

## Mathematical & Safety Invariants

- Lookup finds a key in exactly the home neighborhood recorded by its hop bitmap.
- The load factor never exceeds three quarters after any insertion.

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
