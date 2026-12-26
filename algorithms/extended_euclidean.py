"""Extended Euclidean algorithm, modular inverse, and linear Diophantine solver."""

from __future__ import annotations

from typing import Optional, Tuple


def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """Return ``(g, x, y)`` such that ``a * x + b * y == g == gcd(|a|, |b|)``."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def mod_inverse(a: int, m: int) -> int:
    """Compute the multiplicative inverse of ``a`` modulo ``m``."""
    if m <= 0:
        raise ValueError("Modulus m must be positive")
    g, x, _ = extended_gcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no modular inverse modulo {m}")
    return x % m


def solve_diophantine(a: int, b: int, c: int) -> Optional[Tuple[int, int]]:
    """Return one integer solution ``(x, y)`` to ``a*x + b*y == c``, or ``None``."""
    if a == 0 and b == 0:
        return (0, 0) if c == 0 else None
    g, x0, y0 = extended_gcd(a, b)
    if c % g != 0:
        return None
    scale = c // g
    return x0 * scale, y0 * scale


if __name__ == "__main__":
    g, x, y = extended_gcd(240, 46)
    assert g == 2
    assert 240 * x + 46 * y == 2

    inv = mod_inverse(17, 3120)
    assert (17 * inv) % 3120 == 1

    sol = solve_diophantine(15, 25, 100)
    assert sol is not None and 15 * sol[0] + 25 * sol[1] == 100
    assert solve_diophantine(6, 9, 5) is None
