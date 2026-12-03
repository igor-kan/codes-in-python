# Ternary Search Tree Prefix Dictionary (`ternary_search_tree_py_d65`)

> Category: **String Structures** | Language: **Python 3.11+**

## Overview

Stores a string set in a ternary search tree whose left, middle, and right links encode smaller, next, and greater characters, supporting membership and lexicographic prefix enumeration without a hash table.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(L log A) insertion and lookup for word length L and branching A` |
| **Space Complexity** | `O(total characters) node storage` |

## Mathematical & Safety Invariants

- Prefix enumeration returns exactly the dictionary words sharing that prefix.
- Membership never reports a word that was not inserted.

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
