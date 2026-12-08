# Unbounded Minimum Coin Change (`min_coin_change_d67`)

> Category: **Dynamic Programming** | Language: **Python 3.11+**

## Overview

Computes the fewest coins from an unbounded denomination set that sum to a target amount and reconstructs one optimal sorted combination or reports impossibility.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(A * C) coin-by-amount relaxation with reconstruction choices` |
| **Space Complexity** | `O(A) best-count and choice arrays` |

## Mathematical & Safety Invariants

- The reconstructed combination sums exactly to the target and uses only allowed coins.
- Its length equals the optimal coin count, which is minimal over all combinations.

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
