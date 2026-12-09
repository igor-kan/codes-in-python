# Successive Over-Relaxation Linear Solver (`sor_relaxation_d68`)

> Category: **Linear Systems** | Language: **Python 3.11+**

## Overview

Solves a diagonally dominant linear system by sweeping Gauss-Seidel updates scaled by an over-relaxation factor and stopping when the maximum component residual is small enough.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(I * N^2) relaxation sweeps until the infinity residual meets tolerance` |
| **Space Complexity** | `O(N^2) stored matrix plus O(N) iterate and residual vectors` |

## Mathematical & Safety Invariants

- The reported solution drives the infinity-norm residual below tolerance.
- Zero diagonal pivots and out-of-range relaxation factors are rejected before sweeping.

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
