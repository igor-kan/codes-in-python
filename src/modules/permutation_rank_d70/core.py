from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _validate_permutation(values: List[int]) -> List[int]:
    if not values:
        raise ValidationError("permutation must be non-empty")
    n = len(values)
    seen = [False] * n
    for value in values:
        if value < 0 or value >= n:
            raise ValidationError("entries must lie in the index range")
        if seen[value]:
            raise ValidationError("entries must be distinct")
        seen[value] = True
    return list(values)


def permutation_rank(values: List[int]) -> RankResult:
    perm = _validate_permutation(values)
    n = len(perm)
    pool = list(range(n))
    rank = 0
    for i in range(n):
        position = pool.index(perm[i])
        rank += position * math.factorial(n - 1 - i)
        pool.pop(position)
    return RankResult(rank=rank, size=n)


def permutation_unrank(size: int, rank: int) -> UnrankResult:
    if size < 1:
        raise ValidationError("size must be positive")
    if rank < 0:
        raise ValidationError("rank must be non-negative")
    total = math.factorial(size)
    if rank >= total:
        raise ValidationError("rank exceeds the permutation count")
    pool = list(range(size))
    perm: List[int] = []
    for i in range(size):
        block = math.factorial(size - 1 - i)
        index, rank = divmod(rank, block)
        perm.append(pool.pop(index))
    return UnrankResult(perm=perm, size=size)
