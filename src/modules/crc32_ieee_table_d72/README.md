# Table-Driven CRC-32 IEEE Checksum Engine (`crc32_ieee_table_d72`)

> Category: **Checksums** | Language: **Python 3.11+**

## Overview

Computes the reflected IEEE 802.3 CRC-32 checksum with the 0xEDB88320 polynomial by building a 256-entry lookup table and folding each input byte into the running 32-bit register before final bitwise inversion.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n) byte scan over n input bytes with one table lookup per byte` |
| **Space Complexity** | `O(1) fixed 256-entry lookup table and running register` |

## Mathematical & Safety Invariants

- The checksum of the nine-byte ASCII check vector equals 0xCBF43926.
- The hexadecimal digest is always eight lowercase characters matching the numeric checksum.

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
