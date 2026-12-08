from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _next_power_of_two(n: int) -> int:
    size = 1
    while size < n:
        size <<= 1
    return size


def _compare_swap(
    a: List[int], i: int, j: int, ascending: bool, counter: List[int]
) -> None:
    counter[0] += 1
    if (a[i] > a[j]) == ascending:
        a[i], a[j] = a[j], a[i]


def _bitonic_merge(
    a: List[int], lo: int, cnt: int, ascending: bool, counter: List[int]
) -> None:
    if cnt > 1:
        half = cnt // 2
        for i in range(lo, lo + half):
            _compare_swap(a, i, i + half, ascending, counter)
        _bitonic_merge(a, lo, half, ascending, counter)
        _bitonic_merge(a, lo + half, half, ascending, counter)


def _bitonic_sort_range(
    a: List[int], lo: int, cnt: int, ascending: bool, counter: List[int]
) -> None:
    if cnt > 1:
        half = cnt // 2
        _bitonic_sort_range(a, lo, half, True, counter)
        _bitonic_sort_range(a, lo + half, half, False, counter)
        _bitonic_merge(a, lo, cnt, ascending, counter)


def bitonic_sort(values: List[int]) -> BitonicResult:
    n = len(values)
    if n == 0:
        return BitonicResult(values=[], comparisons=0)
    size = _next_power_of_two(n)
    sentinel = max(values) + 1
    work = list(values) + [sentinel] * (size - n)
    counter = [0]
    _bitonic_sort_range(work, 0, size, True, counter)
    return BitonicResult(values=work[:n], comparisons=counter[0])
