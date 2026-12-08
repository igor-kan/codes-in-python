from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _merge_count(left: List[int], right: List[int]) -> Tuple[List[int], int]:
    merged: List[int] = []
    i = 0
    j = 0
    count = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
            count += len(left) - i
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, count


def _sort_and_count(values: List[int]) -> Tuple[List[int], int]:
    if len(values) <= 1:
        return list(values), 0
    mid = len(values) // 2
    left, left_count = _sort_and_count(values[:mid])
    right, right_count = _sort_and_count(values[mid:])
    merged, cross = _merge_count(left, right)
    return merged, left_count + right_count + cross


def count_inversions(values: List[int]) -> InversionResult:
    merged, total = _sort_and_count(values)
    return InversionResult(count=total, sorted_values=merged)


def inversion_count(values: List[int]) -> int:
    return count_inversions(values).count
