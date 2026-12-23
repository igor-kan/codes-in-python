# Lucas-Lehmer Mersenne Prime Tester (`lucas_lehmer_mersenne_d73`)

> Category: **Number Theory** | Language: **Python 3.11+**

## Overview

Tests whether the Mersenne number two to the p minus one is prime with the Lucas-Lehmer recurrence starting from four and repeatedly substituting s squared minus two modulo the Mersenne number for p minus two rounds.

## Complexity Guarantees

| Metric | Asymptotic Bound |
| :--- | :--- |
| **Time Complexity** | `O(p) modular squarings on O(p log p) bit integers` |
| **Space Complexity** | `O(p) bits for the Mersenne modulus and residue` |

## Mathematical & Safety Invariants

- For odd primes p the algorithm performs exactly p minus two modular squarings.
- The reported primality matches deterministic Miller-Rabin on sixty-four-bit Mersenne numbers.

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
