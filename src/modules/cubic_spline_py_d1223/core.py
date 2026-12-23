from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def fit_natural_spline(xs: List[float], ys: List[float]) -> CubicSpline:
    n = len(xs) - 1
    if n < 2:
        raise ValidationError("need at least 3 knots")
    h = [xs[i + 1] - xs[i] for i in range(n)]
    alpha = [0.0] * n
    for i in range(1, n):
        alpha[i] = (3.0 / h[i]) * (ys[i + 1] - ys[i]) - (3.0 / h[i - 1]) * (ys[i] - ys[i - 1])
    l = [1.0] * (n + 1)
    mu = [0.0] * (n + 1)
    z = [0.0] * (n + 1)
    for i in range(1, n):
        l[i] = 2.0 * (xs[i + 1] - xs[i - 1]) - h[i - 1] * mu[i - 1]
        mu[i] = h[i] / l[i]
        z[i] = (alpha[i] - h[i - 1] * z[i - 1]) / l[i]
    c = [0.0] * (n + 1)
    b = [0.0] * n
    d = [0.0] * n
    for j in range(n - 1, -1, -1):
        c[j] = z[j] - mu[j] * c[j + 1]
        b[j] = (ys[j + 1] - ys[j]) / h[j] - h[j] * (c[j + 1] + 2.0 * c[j]) / 3.0
        d[j] = (c[j + 1] - c[j]) / (3.0 * h[j])
    return CubicSpline(tuple(xs), tuple(ys[:n]), tuple(b), tuple(c[:n]), tuple(d))


def eval_spline(sp: CubicSpline, x: float) -> float:
    i = len(sp.a) - 1
    for j in range(len(sp.a)):
        if x <= sp.xs[j + 1]:
            i = j
            break
    dx = x - sp.xs[i]
    return sp.a[i] + sp.b[i] * dx + sp.c[i] * dx * dx + sp.d[i] * dx * dx * dx
