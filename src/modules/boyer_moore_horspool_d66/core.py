from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def shift_table(pattern: str) -> Dict[str, int]:
    table: Dict[str, int] = {}
    last = len(pattern) - 1
    for index in range(last):
        table[pattern[index]] = last - index
    return table


def horspool_search(pattern: str, text: str) -> HorspoolResult:
    if pattern == "":
        return HorspoolResult(
            matches=len(text) + 1, positions=list(range(len(text) + 1))
        )
    m = len(pattern)
    n = len(text)
    if m > n:
        return HorspoolResult(matches=0, positions=[])
    table = shift_table(pattern)
    positions: List[int] = []
    i = 0
    while i <= n - m:
        j = m - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            positions.append(i)
            i += 1
        else:
            i += table.get(text[i + m - 1], m)
    return HorspoolResult(matches=len(positions), positions=positions)
