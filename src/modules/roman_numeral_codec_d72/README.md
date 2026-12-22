# Canonical Roman Numeral Codec (`roman_numeral_codec_d72`)

> Category: **Encoding** | Language: **Python 3.11+**

## Overview

Converts integers in the inclusive range one through 3999 into subtractive Roman numerals using fourteen denomination pairs, and decodes numerals with adjacent-pair subtraction before verifying canonical re-encoding.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(log n) greedy symbol emission and O(m) numeral validation` |
| **Space Complexity** | `O(1) fixed symbol tables plus output characters` |

## Mathematical & Safety Invariants

- Decoding an encoded integer returns that exact integer for values from one through 3999.
- Re-encoding any decoded numeral reproduces the original canonical numeral string.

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
