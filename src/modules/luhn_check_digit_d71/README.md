# Luhn Mod-10 Check Digit Engine (`luhn_check_digit_d71`)

> Category: **Checksums** | Language: **Python 3.11+**

## Overview

Computes the Luhn check digit for a decimal payload by doubling every second digit from the right and subtracting nine from two-digit products, then validates complete numbers by comparing the trailing digit against the recomputed payload check value.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n) reversed digit scan over n decimal characters` |
| **Space Complexity** | `O(1) accumulator word beyond the input string` |

## Mathematical & Safety Invariants

- Appending the computed check digit always produces a number accepted by validation.
- Every computed check digit lies in the inclusive range zero through nine.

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
