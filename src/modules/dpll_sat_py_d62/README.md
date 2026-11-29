# DPLL Unit-Propagation CNF Satisfiability Solver (`dpll_sat_py_d62`)

> Category: **Constraint Solving** | Language: **Python 3.11+**

## Overview

Decides propositional CNF satisfiability with iterative unit propagation, shortest-clause branching, and a full assignment certificate when the formula is satisfiable.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `Exponential worst case with unit propagation pruning` |
| **Space Complexity** | `O(clauses * literals) working CNF` |

## Mathematical & Safety Invariants

- A reported satisfying assignment satisfies every input clause.
- A reported unsatisfiable verdict agrees with exhaustive search on small variable counts.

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
