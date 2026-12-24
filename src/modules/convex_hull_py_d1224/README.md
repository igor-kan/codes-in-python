# Andrew Monotone Chain Integer 2D Convex Hull & Area (`convex_hull_py_d1224`)

> Category: **Computational Geometry** | Language: **Python 3.11+**

## Overview

Computes exact minimal counter-clockwise convex hull vertices and twice signed shoelace area on integer points.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N log N) lexicographic sort + CCW stack sweeps` |
| **Space Complexity** | `O(N)` |

## Mathematical & Safety Invariants

- Interior and collinear boundary points are stripped cleanly.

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
