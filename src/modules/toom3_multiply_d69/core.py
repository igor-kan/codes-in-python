from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _toom3_core(a: int, b: int) -> Tuple[int, int]:
    if a == 0 or b == 0:
        return 0, 0
    if a < 0:
        value, depth = _toom3_core(-a, b)
        return -value, depth
    if b < 0:
        value, depth = _toom3_core(a, -b)
        return -value, depth
    if a.bit_length() <= 96 or b.bit_length() <= 96:
        return a * b, 0
    width = (max(a.bit_length(), b.bit_length()) + 2) // 3
    mask = (1 << width) - 1
    x0 = a & mask
    x1 = (a >> width) & mask
    x2 = a >> (2 * width)
    y0 = b & mask
    y1 = (b >> width) & mask
    y2 = b >> (2 * width)
    v0, d0 = _toom3_core(x0, y0)
    v1, d1 = _toom3_core(x0 + x1 + x2, y0 + y1 + y2)
    vm, dm = _toom3_core(x0 - x1 + x2, y0 - y1 + y2)
    v2, d2 = _toom3_core(x0 + 2 * x1 + 4 * x2, y0 + 2 * y1 + 4 * y2)
    vinf, dinf = _toom3_core(x2, y2)
    c0 = v0
    c4 = vinf
    s1 = v1 - c0 - c4
    s2 = vm - c0 - c4
    c2 = (s1 + s2) // 2
    a13 = s1 - c2
    net = v2 - c0 - 4 * c2 - 16 * c4
    c3 = (net // 2 - a13) // 3
    c1 = a13 - c3
    value = (
        c0
        + (c1 << width)
        + (c2 << (2 * width))
        + (c3 << (3 * width))
        + (c4 << (4 * width))
    )
    return value, 1 + max(d0, d1, dm, d2, dinf)


def toom3_multiply(a: int, b: int) -> ToomResult:
    if not isinstance(a, int) or not isinstance(b, int):
        raise ValidationError("operands must be integers")
    value, depth = _toom3_core(a, b)
    return ToomResult(product=value, levels=depth)
