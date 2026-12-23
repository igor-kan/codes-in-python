# Aho-Corasick Multi-Pattern Failure-Link Trie Automaton (`aho_corasick_py_d1223`)

> Category: **String Matching** | Language: **Python 3.11+**

## Overview

Constructs a multi-pattern trie with BFS failure links in pure Python dict nodes to tally overlapping dictionary matches in one scan.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(sum |pat| + |text|) linear multi-pattern scan` |
| **Space Complexity** | `O(sum |pat|)` |

## Mathematical & Safety Invariants

- Total match count matches sum of individual substring counts.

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
