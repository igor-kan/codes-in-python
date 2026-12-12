# Burnside Necklace and Bracelet Counter (`burnside_necklace_d70`)

> Category: **Combinatorics** | Language: **Python 3.11+**

## Overview

Counts colorings of a circular string up to rotation as necklaces and up to rotation together with reflection as bracelets, applying Burnside's lemma with the rotation stabilizer orders taken from the gcd of the shift and the bead count.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N log N) Burnside aggregation over N rotations and reflections` |
| **Space Complexity** | `O(1) accumulator words beyond the integer results` |

## Mathematical & Safety Invariants

- Every bracelet count is at most the matching necklace count for the same beads and colors.
- With a single color both the necklace and bracelet counts equal exactly one.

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
