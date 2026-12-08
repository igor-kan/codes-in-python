# Gale-Shapley Stable Marriage Matcher (`stable_marriage_d67`)

> Category: **Matching and Stability** | Language: **Python 3.11+**

## Overview

Runs the Gale-Shapley deferred-acceptance procedure on equal-sized proposer and receiver sets and returns a perfect matching that admits no blocking pair.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(N^2) proposals with O(1) preference-ranking lookups` |
| **Space Complexity** | `O(N^2) rank tables and partner arrays` |

## Mathematical & Safety Invariants

- The returned matching pairs every participant exactly once.
- No unmatched pair would both prefer each other over their assigned partners.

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
