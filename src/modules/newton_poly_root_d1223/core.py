from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def horner_val_deriv(coeffs_desc: List[float], x: float) -> Tuple[float, float]:
    p = 0.0
    dp = 0.0
    for c in coeffs_desc:
        dp = dp * x + p
        p = p * x + c
    return p, dp


def newton_poly_root(coeffs_desc: List[float], x0: float, tol: float = 1e-12) -> PolyRoot:
    x = float(x0)
    for it in range(1, 60):
        val, der = horner_val_deriv(coeffs_desc, x)
        if abs(val) < tol:
            return PolyRoot(x=x, residual=abs(val), iters=it)
        if abs(der) < 1e-15:
            raise ValidationError("zero derivative encountered")
        x -= val / der
    val, _ = horner_val_deriv(coeffs_desc, x)
    return PolyRoot(x=x, residual=abs(val), iters=60)
