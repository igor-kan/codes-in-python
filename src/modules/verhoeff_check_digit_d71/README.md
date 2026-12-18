# Verhoeff Dihedral Check Digit Engine (`verhoeff_check_digit_d71`)

> Category: **Checksums** | Language: **Python 3.11+**

## Overview

Evaluates the Verhoeff checksum by folding every digit from the right through the dihedral group permutation and multiplication tables, generating the trailing check digit through the inverse element and validating numbers by requiring the full checksum to collapse to the identity.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n) reversed scan over n decimal digits using fixed group tables` |
| **Space Complexity** | `O(1) accumulator word beyond the input string` |

## Mathematical & Safety Invariants

- Appending the generated check digit always yields a zero Verhoeff checksum.
- The reported expected check digit matches the inversion of the payload checksum state.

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
