from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _flip_prefix(arr: List[int], size: int) -> None:
    left = 0
    right = size - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1


def pancake_sort(values: List[int]) -> PancakeResult:
    arr = list(values)
    n = len(arr)
    flips: List[int] = []
    for size in range(n, 1, -1):
        max_idx = 0
        for i in range(1, size):
            if arr[i] > arr[max_idx]:
                max_idx = i
        if max_idx == size - 1:
            continue
        if max_idx != 0:
            _flip_prefix(arr, max_idx + 1)
            flips.append(max_idx + 1)
        _flip_prefix(arr, size)
        flips.append(size)
    return PancakeResult(values=arr, flips=flips)
