# PackBits Run-Length Byte Codec (`packbits_rle_codec_d73`)

> Category: **Compression** | Language: **Python 3.11+**

## Overview

Implements the PackBits run-length format using literal control bytes for up to one hundred twenty-eight verbatim values, negative control bytes for repeated runs, and no-op padding bytes tolerated by the decoder.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n) single pass over n input bytes during encoding and decoding` |
| **Space Complexity** | `O(n) output buffer proportional to the payload size` |

## Mathematical & Safety Invariants

- Decoding any encoded byte sequence reproduces the exact original bytes.
- Every emitted literal control byte never exceeds its one hundred twenty-eight byte bound.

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
