# Adaptive-Style Range Arithmetic Byte Coder (`arithmetic_range_coding_d73`)

> Category: **Compression** | Language: **Python 3.11+**

## Overview

Compresses byte strings with a thirty-two-bit integer arithmetic coder that serializes a compact symbol frequency header, narrows the coding interval for every byte plus an end marker, and renormalizes with underflow bit buffering.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n) interval updates and bit emissions over n encoded bytes` |
| **Space Complexity** | `O(n + sigma) encoded bitstream and frequency table` |

## Mathematical & Safety Invariants

- Decoding any encoded stream reproduces the original byte string exactly.
- The serialized header length plus emitted bit payload equals the returned encoded size.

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
