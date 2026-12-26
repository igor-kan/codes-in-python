"""Generalized Chinese Remainder Theorem (CRT) solver.

Solves systems of simultaneous congruences ``x ≡ a_i (mod m_i)`` even when
the moduli are NOT pairwise coprime, detecting inconsistencies when they exist.
"""

from __future__ import annotations

from typing import Optional, Sequence, Tuple


def _egcd(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = _egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def crt_pair(a1: int, m1: int, a2: int, m2: int) -> Optional[Tuple[int, int]]:
    """Combine ``x ≡ a1 (mod m1)`` and ``x ≡ a2 (mod m2)``, or return ``None``."""
    g, p, _ = _egcd(m1, m2)
    diff = a2 - a1
    if diff % g != 0:
        return None
    lcm = (m1 // g) * m2
    step = m2 // g
    k = ((diff // g) * p) % step
    x = (a1 + m1 * k) % lcm
    return x, lcm


def solve_crt(remainders: Sequence[int], moduli: Sequence[int]) -> Optional[Tuple[int, int]]:
    """Solve a system of congruences, returning ``(x, lcm_mod)`` or ``None``."""
    if len(remainders) != len(moduli) or not moduli:
        raise ValueError("remainders and moduli must be non-empty and equal length")
    x = remainders[0] % moduli[0]
    m = moduli[0]
    for a_i, m_i in zip(remainders[1:], moduli[1:]):
        if m_i <= 0:
            raise ValueError("All moduli must be positive")
        merged = crt_pair(x, m, a_i % m_i, m_i)
        if merged is None:
            return None
        x, m = merged
    return x, m


if __name__ == "__main__":
    # Classic coprime example: x ≡ 2 (mod 3), 3 (mod 5), 2 (mod 7) => 23 (mod 105)
    assert solve_crt([2, 3, 2], [3, 5, 7]) == (23, 105)
    # Non-coprime consistent example: x ≡ 1 (mod 4), 3 (mod 6) => 9 (mod 12)
    assert solve_crt([1, 3], [4, 6]) == (9, 12)
    # Non-coprime inconsistent example: x ≡ 1 (mod 4), 2 (mod 6)
    assert solve_crt([1, 2], [4, 6]) is None
