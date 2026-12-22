# Half-Open Interval Sweep-Line Overlap Counter (`sweep_interval_overlap_d72`)

> Category: **Computational Geometry** | Language: **Python 3.11+**

## Overview

Computes the maximum number of simultaneously active half-open intervals by sorting ordered end-before-start sweep events and tracking the running active count together with the coordinate where the peak is first achieved.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n log n) event sorting over two endpoints per interval for n intervals` |
| **Space Complexity** | `O(n) event list containing two entries per interval` |

## Mathematical & Safety Invariants

- Touching intervals whose end equals the next start never overlap.
- The peak coordinate is covered by exactly the reported maximum number of intervals.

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
