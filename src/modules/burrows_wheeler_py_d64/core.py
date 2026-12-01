from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def bwt_transform(data: str) -> Tuple[str, int]:
    n = len(data)
    if n == 0:
        return ("", 0)
    rotations = [data[i:] + data[:i] for i in range(n)]
    order = sorted(range(n), key=lambda i: rotations[i])
    transformed = "".join(rotations[i][-1] for i in order)
    primary = order.index(0)
    return (transformed, primary)


def bwt_inverse(transformed: str, primary: int) -> str:
    n = len(transformed)
    if n == 0:
        return ""
    if primary < 0 or primary >= n:
        raise ValidationError("primary index out of range")
    counts: Dict[str, int] = {}
    for ch in transformed:
        counts[ch] = counts.get(ch, 0) + 1
    starts: Dict[str, int] = {}
    total = 0
    for ch in sorted(counts):
        starts[ch] = total
        total += counts[ch]
    rank = [0] * n
    seen: Dict[str, int] = {}
    for i, ch in enumerate(transformed):
        rank[i] = starts[ch] + seen.get(ch, 0)
        seen[ch] = seen.get(ch, 0) + 1
    out = [""] * n
    idx = primary
    for i in range(n - 1, -1, -1):
        ch = transformed[idx]
        out[i] = ch
        idx = rank[idx]
    return "".join(out)


def bwt_stats(data: str) -> BWTStats:
    transformed, primary = bwt_transform(data)
    return BWTStats(length=len(transformed), primary=primary)
