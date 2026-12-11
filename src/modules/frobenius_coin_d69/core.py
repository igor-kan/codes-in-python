from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def frobenius_number(coins: List[int]) -> FrobeniusResult:
    if not coins:
        raise ValidationError("coin set must be non-empty")
    unique = sorted(set(coins))
    if unique[0] <= 0:
        raise ValidationError("coin denominations must be positive")
    if len(unique) < 2:
        raise ValidationError("coin set must contain at least two denominations")
    common = 0
    for coin in unique:
        common = math.gcd(common, coin)
    if common != 1:
        raise ValidationError("coin denominations must be coprime")
    base = unique[0]
    infinity = 1 << 62
    dist = [infinity] * base
    dist[0] = 0
    heap: List[Tuple[int, int]] = [(0, 0)]
    others = [coin for coin in unique if coin % base != 0]
    while heap:
        current, residue = heapq.heappop(heap)
        if current != dist[residue]:
            continue
        for coin in others:
            step = (residue + coin) % base
            candidate = current + coin
            if candidate < dist[step]:
                dist[step] = candidate
                heapq.heappush(heap, (candidate, step))
    if any(value == infinity for value in dist):
        raise ValidationError("coin set does not cover every residue")
    conductor = max(dist)
    return FrobeniusResult(
        frobenius=conductor - base,
        conductor=conductor,
        residues=list(dist),
    )
