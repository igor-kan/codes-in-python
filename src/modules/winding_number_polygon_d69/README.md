# Winding Number Point-In-Polygon Classifier (`winding_number_polygon_d69`)

> Category: **Computational Geometry** | Language: **Python 3.11+**

## Overview

Classifies a point against an arbitrary polygon by counting signed upward and downward crossings of the horizontal ray, so clockwise and counter-clockwise winding numbers are reported directly.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N) signed edge-crossing accumulation around the polygon loop` |
| **Space Complexity** | `O(1) integer winding counter beyond the vertex list` |

## Mathematical & Safety Invariants

- The inside flag is exactly the nonzero winding rule applied to the returned integer.
- Cyclic rotations of the vertex list and integer translations preserve the winding number.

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
