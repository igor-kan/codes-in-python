# Elias-Fano Monotone Sequence with Rank and Predecessor (`elias_fano_py_d63`)

> Category: **Succinct Structures** | Language: **Python 3.11+**

## Overview

Encodes a sorted nonnegative integer sequence by splitting each value into fixed low bits and unary-coded high bits, supporting direct selection plus rank and predecessor queries without a stored value array.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(log n) rank and predecessor on decoded values` |
| **Space Complexity** | `O(n) low bits plus unary high-bit vector` |

## Mathematical & Safety Invariants

- Selecting every position reconstructs the original nondecreasing sequence.
- Rank of a probe equals the number of encoded values less than or equal to it.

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
