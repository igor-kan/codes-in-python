from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def merge_intervals(intervals: List[Tuple[int, int]]) -> MergeResult:
    cleaned: List[Tuple[int, int]] = []
    for start, end in intervals:
        if start > end:
            raise ValidationError("interval start must not exceed end")
        cleaned.append((start, end))
    cleaned.sort()
    merged: List[Tuple[int, int]] = []
    for start, end in cleaned:
        if merged and start <= merged[-1][1]:
            last_start, last_end = merged[-1]
            if end > last_end:
                merged[-1] = (last_start, end)
        else:
            merged.append((start, end))
    return MergeResult(
        intervals=merged, merged_count=len(intervals) - len(merged)
    )


def union_measure(intervals: List[Tuple[int, int]]) -> int:
    points = sorted({p for start, end in intervals for p in (start, end)})
    total = 0
    for left, right in zip(points, points[1:]):
        mid2 = left + right
        if any(2 * start <= mid2 <= 2 * end for start, end in intervals):
            total += right - left
    return total
