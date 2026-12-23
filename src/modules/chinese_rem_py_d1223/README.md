# Extended-Euclidean Generalized Chinese Remainder Theorem Solver (`chinese_rem_py_d1223`)

> Category: **Number Theory** | Language: **Python 3.11+**

## Overview

Combines simultaneous congruences x == a_i (mod m_i) including non-coprime moduli when compatible.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(K log M) iterative congruence merge via Extended GCD` |
| **Space Complexity** | `O(1)` |

## Mathematical & Safety Invariants

- Solution x satisfies x % m_i == a_i % m_i for every congruence pair.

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
