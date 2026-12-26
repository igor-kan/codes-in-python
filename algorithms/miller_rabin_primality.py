"""Miller-Rabin primality test.

Uses fixed witness bases that are deterministic for all 64-bit integers
(``n < 3,317,044,064,679,887,385,961,981``) and strongly probabilistic beyond.
"""

from __future__ import annotations

_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n: int) -> bool:
    """Return ``True`` if ``n`` is prime, ``False`` if composite."""
    if n < 2:
        return False
    for p in _BASES:
        if n == p:
            return True
        if n % p == 0:
            return False

    # Write n - 1 = d * 2^s with d odd
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1

    for a in _BASES:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


if __name__ == "__main__":
    primes = [2, 3, 5, 7, 11, 97, 1000003, 1_000_000_007, 2**61 - 1]
    composites = [-5, 0, 1, 4, 9, 561, 1105, 1729, 341550071728321]  # includes Carmichael numbers
    for p in primes:
        assert is_prime(p), f"Expected prime: {p}"
    for c in composites:
        assert not is_prime(c), f"Expected composite: {c}"
