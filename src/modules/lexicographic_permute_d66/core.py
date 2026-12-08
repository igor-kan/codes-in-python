from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

import math


def next_permutation(values: List[int]) -> PermutationStep:
    perm = list(values)
    n = len(perm)
    i = n - 2
    while i >= 0 and perm[i] >= perm[i + 1]:
        i -= 1
    if i < 0:
        perm.reverse()
        return PermutationStep(is_last=True, values=perm)
    j = n - 1
    while perm[j] <= perm[i]:
        j -= 1
    perm[i], perm[j] = perm[j], perm[i]
    perm[i + 1:] = reversed(perm[i + 1:])
    return PermutationStep(is_last=False, values=perm)


def kth_permutation(n: int, k: int) -> List[int]:
    if n < 0:
        raise ValidationError("n must be non-negative")
    if k < 0:
        raise ValidationError("k must be non-negative")
    total = math.factorial(n)
    if k >= total:
        raise ValidationError("k exceeds the permutation count")
    items = list(range(n))
    result: List[int] = []
    for size in range(n, 0, -1):
        block = math.factorial(size - 1)
        index = k // block
        k %= block
        result.append(items.pop(index))
    return result


def permutation_rank(values: List[int]) -> int:
    if len(set(values)) != len(values):
        raise ValidationError("values must be distinct")
    n = len(values)
    remaining = sorted(values)
    rank = 0
    for i, value in enumerate(values):
        position = remaining.index(value)
        rank += position * math.factorial(n - 1 - i)
        remaining.pop(position)
    return rank
