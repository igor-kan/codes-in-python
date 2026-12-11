# Borwein Quartic Pi Iteration (`borwein_quartic_pi_d69`)

> Category: **Numerical Analysis** | Language: **Python 3.11+**

## Overview

Approximates pi with the Borwein quartic iteration, which squares the precision roughly fourfold per step from the seed six minus four root two and reports the absolute residual against the libm constant.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(I) quartic-order iterations to reach machine-precision pi` |
| **Space Complexity** | `O(1) scalar iteration state for the aggregate term and quartic seed` |

## Mathematical & Safety Invariants

- The reported value converges to pi and the residual equals the absolute error against libm.
- Two iterations already drive the error below a tight machine-level tolerance.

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
