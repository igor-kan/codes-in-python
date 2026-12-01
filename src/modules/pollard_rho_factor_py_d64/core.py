from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        x = 2
        y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            diff = x - y
            if diff < 0:
                diff = -diff
            d = math.gcd(diff, n)
        if d != n:
            return d
        c += 1


def factorize(n: int) -> List[int]:
    if n < 2:
        raise ValidationError("n must be at least two")
    factors: List[int] = []
    stack = [n]
    while stack:
        value = stack.pop()
        if value == 1:
            continue
        if is_prime(value):
            factors.append(value)
            continue
        divisor = pollard_rho(value)
        stack.append(divisor)
        stack.append(value // divisor)
    factors.sort()
    return factors


def factor_stats(n: int) -> FactorStats:
    factors = factorize(n)
    return FactorStats(value=n, distinct=len(set(factors)), total=len(factors))
