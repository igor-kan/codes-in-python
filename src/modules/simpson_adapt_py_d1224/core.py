from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

from typing import Callable

def _simp(f: Callable[[float], float], a: float, b: float) -> float:
    return (b - a) / 6.0 * (f(a) + 4.0 * f(0.5 * (a + b)) + f(b))


def adaptive_simpson(f: Callable[[float], float], a: float, b: float, tol: float = 1e-9) -> QuadEstimate:
    def rec(lo: float, hi: float, eps: float, whole: float, depth: int) -> float:
        mid = 0.5 * (lo + hi)
        left = _simp(f, lo, mid)
        right = _simp(f, mid, hi)
        delta = left + right - whole
        if depth <= 0 or abs(delta) <= 15.0 * eps:
            return left + right + delta / 15.0
        return rec(lo, mid, eps * 0.5, left, depth - 1) + rec(mid, hi, eps * 0.5, right, depth - 1)

    val = rec(a, b, tol, _simp(f, a, b), 18)
    return QuadEstimate(value=val, error_tol=tol)
