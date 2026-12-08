from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def z_values(text: str) -> List[int]:
    n = len(text)
    z = [0] * n
    left = right = 0
    for i in range(1, n):
        if i < right:
            z[i] = min(right - i, z[i - left])
        while i + z[i] < n and text[z[i]] == text[i + z[i]]:
            z[i] += 1
        if i + z[i] > right:
            left = i
            right = i + z[i]
    return z


def z_search(pattern: str, text: str) -> ZMatchResult:
    if pattern == "":
        return ZMatchResult(
            matches=len(text) + 1, positions=list(range(len(text) + 1))
        )
    combined = pattern + "\x00" + text
    z = z_values(combined)
    m = len(pattern)
    positions = [i - m - 1 for i in range(m + 1, len(combined)) if z[i] >= m]
    return ZMatchResult(matches=len(positions), positions=positions)
