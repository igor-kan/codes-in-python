# Pollard Rho Integer Factorization with Miller-Rabin (`pollard_rho_factor_py_d64`)

> Category: **Number Theory** | Language: **Python 3.11+**

## Overview

Factors integers with a deterministic Miller-Rabin primality test and Pollard rho cycle finding, repeatedly splitting composite values so the returned factors are primes in ascending order with multiplicity.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(n^1/4) expected per nontrivial factor` |
| **Space Complexity** | `O(log n) recursion stack plus factor list` |

## Mathematical & Safety Invariants

- The product of all returned factors equals the input integer.
- Every returned factor passes the Miller-Rabin primality test.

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
