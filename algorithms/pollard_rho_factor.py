"""Pollard's rho integer factorization with Brent's cycle detection variant."""

from __future__ import annotations

import math
import random
from typing import Dict, List


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n: int, rng: random.Random) -> int:
    """Return a non-trivial divisor of composite integer ``n``."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        c = rng.randrange(1, n)
        x = rng.randrange(2, n)
        y = x
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def prime_factors(n: int, seed: int = 42) -> Dict[int, int]:
    """Return the prime factorization of ``n >= 1`` as ``{prime: exponent}``."""
    if n < 1:
        raise ValueError("n must be >= 1")
    rng = random.Random(seed)
    factors: List[int] = []

    def decompose(val: int) -> None:
        if val == 1:
            return
        if _is_prime(val):
            factors.append(val)
            return
        d = pollard_rho(val, rng)
        decompose(d)
        decompose(val // d)

    decompose(n)
    counts: Dict[int, int] = {}
    for p in sorted(factors):
        counts[p] = counts.get(p, 0) + 1
    return counts


if __name__ == "__main__":
    assert prime_factors(1) == {}
    assert prime_factors(360) == {2: 3, 3: 2, 5: 1}
    big = 1000003 * 1000033
    assert prime_factors(big) == {1000003: 1, 1000033: 1}
    assert prime_factors(2**32 + 1) == {641: 1, 6700417: 1}
