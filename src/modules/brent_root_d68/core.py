from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def brent_root(
    func,
    lower: float,
    upper: float,
    tolerance: float = 1e-12,
    max_iter: int = 200,
) -> RootResult:
    if tolerance <= 0.0:
        raise ValidationError("tolerance must be positive")
    if max_iter <= 0:
        raise ValidationError("max_iter must be positive")
    if lower >= upper:
        raise ValidationError("lower bound must be below upper bound")
    fa = func(lower)
    fb = func(upper)
    if fa == 0.0:
        return RootResult(root=lower, iterations=0)
    if fb == 0.0:
        return RootResult(root=upper, iterations=0)
    if fa * fb > 0.0:
        raise ValidationError("bracket does not straddle a sign change")
    a, b, c = float(lower), float(upper), float(lower)
    fc = fa
    d = e = b - a
    for it in range(1, max_iter + 1):
        if fb * fc > 0.0:
            c, fc = a, fa
            d = e = b - a
        if abs(fc) < abs(fb):
            a, b, c = b, c, b
            fa, fb, fc = fb, fc, fb
        tol = 2.0 * 2.220446049250313e-16 * abs(b) + 0.5 * tolerance
        midpoint = 0.5 * (c - b)
        if abs(midpoint) <= tol or fb == 0.0:
            return RootResult(root=b, iterations=it - 1)
        if abs(e) >= tol and abs(fa) > abs(fb):
            s = fb / fa
            if a == c:
                p = 2.0 * midpoint * s
                q = 1.0 - s
            else:
                q = fa / fc
                r = fb / fc
                p = s * (2.0 * midpoint * q * (q - r) - (b - a) * (r - 1.0))
                q = (q - 1.0) * (r - 1.0) * (s - 1.0)
            if p > 0.0:
                q = -q
            else:
                p = -p
            if 2.0 * p < min(3.0 * midpoint * q - abs(tol * q), abs(e * q)):
                e = d
                d = p / q
            else:
                d = midpoint
                e = midpoint
        else:
            d = midpoint
            e = midpoint
        a, fa = b, fb
        if abs(d) > tol:
            b += d
        else:
            b += tol if midpoint > 0.0 else -tol
        fb = func(b)
    return RootResult(root=b, iterations=max_iter)
