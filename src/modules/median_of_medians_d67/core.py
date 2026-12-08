from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _partition(a: List[int], lo: int, hi: int, pivot_index: int) -> int:
    a[lo], a[pivot_index] = a[pivot_index], a[lo]
    pivot = a[lo]
    i = lo + 1
    j = hi
    while True:
        while i <= j and a[i] < pivot:
            i += 1
        while i <= j and a[j] > pivot:
            j -= 1
        if i > j:
            break
        a[i], a[j] = a[j], a[i]
        i += 1
        j -= 1
    a[lo], a[j] = a[j], a[lo]
    return j


def _select(a: List[int], lo: int, hi: int, k: int) -> int:
    while True:
        if lo == hi:
            return a[lo]
        medians: List[int] = []
        i = lo
        while i <= hi:
            group = a[i: min(i + 5, hi + 1)]
            medians.append(sorted(group)[len(group) // 2])
            i += 5
        pivot_value = _select(medians, 0, len(medians) - 1, len(medians) // 2)
        pivot_index = a.index(pivot_value, lo, hi + 1)
        p = _partition(a, lo, hi, pivot_index)
        if k == p:
            return a[p]
        if k < p:
            hi = p - 1
        else:
            lo = p + 1


def median_of_medians_kth(values: List[int], k: int) -> SelectResult:
    if k < 0 or k >= len(values):
        raise ValidationError("k is outside the value range")
    work = list(values)
    return SelectResult(value=_select(work, 0, len(work) - 1, k), comparisons=0)
