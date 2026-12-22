# Base58 Bitcoin Alphabet Codec (`base58_codec_d72`)

> Category: **Encoding** | Language: **Python 3.11+**

## Overview

Encodes arbitrary byte strings into the Bitcoin Base58 alphabet by preserving leading zero bytes as leading ones and translating the big-endian integer remainder digits, with an inverse decoder that rejects ambiguous characters.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n^2) repeated base-58 divmod over n input bytes in the worst case` |
| **Space Complexity** | `O(n) digit buffer proportional to the encoded length` |

## Mathematical & Safety Invariants

- Decoding any encoded byte string reproduces the original leading zero bytes and payload.
- Every encoded character belongs to the 58-character alphabet excluding zero, capital O, capital I, and lowercase l.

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
