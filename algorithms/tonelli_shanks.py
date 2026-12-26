"""Tonelli-Shanks algorithm for computing modular square roots modulo an odd prime ``p``.

Finds ``r`` such that ``r^2 ≡ n (mod p)``, or returns ``None`` if ``n`` is a
quadratic non-residue modulo ``p``.
"""

from __future__ import annotations

from typing import Optional


def tonelli_shanks(n: int, p: int) -> Optional[int]:
    """Return a square root of ``n`` modulo prime ``p``, or ``None``."""
    n %= p
    if n == 0:
        return 0
    if p == 2:
        return n
    if pow(n, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(n, (p + 1) // 4, p)

    q = p - 1
    s = 0
    while q % 2 == 0:
        q //= 2
        s += 1

    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1

    m = s
    c = pow(z, q, p)
    t = pow(n, q, p)
    r = pow(n, (q + 1) // 2, p)

    while t != 1:
        i = 1
        tmp = (t * t) % p
        while tmp != 1:
            tmp = (tmp * tmp) % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m = i
        c = (b * b) % p
        t = (t * c) % p
        r = (r * b) % p

    return r


if __name__ == "__main__":
    for n, p in [(2, 7), (5, 41), (10, 13), (2, 17), (12345, 1_000_000_007)]:
        root = tonelli_shanks(n, p)
        assert root is not None
        assert (root * root) % p == n % p
    assert tonelli_shanks(3, 7) is None
    assert tonelli_shanks(2, 5) is None
    assert tonelli_shanks(0, 17) == 0
