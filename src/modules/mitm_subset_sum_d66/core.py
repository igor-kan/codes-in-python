from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

import bisect


def half_sums(values: List[int]) -> List[int]:
    out = [0]
    for value in values:
        out += [current + value for current in out]
    return out


def mitm_subset_sum(values: List[int], target: int) -> MitmResult:
    mid = len(values) // 2
    left = half_sums(values[:mid])
    right = half_sums(values[mid:])
    left_set = set(left)
    found = any((target - value) in left_set for value in right)
    ordered = sorted(right)
    best = None
    for value in left:
        need = target - value
        pos = bisect.bisect_left(ordered, need)
        for idx in (pos - 1, pos):
            if 0 <= idx < len(ordered):
                candidate = value + ordered[idx]
                if best is None:
                    best = candidate
                elif abs(candidate - target) < abs(best - target):
                    best = candidate
                elif abs(candidate - target) == abs(best - target) and candidate < best:
                    best = candidate
    return MitmResult(found=found, closest=0 if best is None else best)


def brute_subset_sums(values: List[int]) -> List[int]:
    return half_sums(values)
