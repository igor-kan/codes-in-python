from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def totient_sieve(limit: int) -> TotientResult:
    if limit < 0:
        raise ValidationError("limit must be non-negative")
    phi = list(range(limit + 1))
    primes: List[int] = []
    is_composite = [False] * (limit + 1)
    for i in range(2, limit + 1):
        if not is_composite[i]:
            primes.append(i)
            phi[i] = i - 1
        for p in primes:
            product = i * p
            if product > limit:
                break
            is_composite[product] = True
            if i % p == 0:
                phi[product] = phi[i] * p
                break
            phi[product] = phi[i] * (p - 1)
    count = 0
    for idx in range(1, limit + 1):
        if phi[idx] >= 1:
            count += 1
    return TotientResult(phi=phi, count=count)
