from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def lis_length(values: List[int]) -> int:
    tails: List[int] = []
    for value in values:
        lo = 0
        hi = len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] < value:
                lo = mid + 1
            else:
                hi = mid
        if lo == len(tails):
            tails.append(value)
        else:
            tails[lo] = value
    return len(tails)


def lis_sequence(values: List[int]) -> List[int]:
    if not values:
        return []
    tails: List[int] = []
    tail_index: List[int] = []
    previous = [-1] * len(values)
    for index, value in enumerate(values):
        lo = 0
        hi = len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] < value:
                lo = mid + 1
            else:
                hi = mid
        if lo > 0:
            previous[index] = tail_index[lo - 1]
        if lo == len(tails):
            tails.append(value)
            tail_index.append(index)
        else:
            tails[lo] = value
            tail_index[lo] = index
    sequence: List[int] = []
    cursor = tail_index[-1]
    while cursor != -1:
        sequence.append(values[cursor])
        cursor = previous[cursor]
    sequence.reverse()
    return sequence


def lis_result(values: List[int]) -> LISResult:
    sequence = lis_sequence(values)
    return LISResult(length=len(sequence), sequence=sequence)
