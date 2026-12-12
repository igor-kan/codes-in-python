# Nim-Sum Winning Move Analyzer (`nim_sum_d70`)

> Category: **Game Theory** | Language: **Python 3.11+**

## Overview

Evaluates a normal-play Nim position by folding every pile size with exclusive-or and, when the nim-sum is nonzero, selects the first pile whose reduction clears that sum, returning the zero-based pile index and the exact number of counters to remove.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(P) exclusion scan over P piles for the nim-sum and a legal move` |
| **Space Complexity** | `O(1) accumulator word beyond the pile list` |

## Mathematical & Safety Invariants

- A winning position always exposes a pile that reduces the nim-sum to zero.
- Applying the recommended move leaves a losing position with a zero nim-sum.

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
