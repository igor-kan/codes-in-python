"""Conjugate Gradient (CG) iterative solver for symmetric positive-definite systems.

Minimizes the quadratic energy functional along A-conjugate search directions.
In exact arithmetic, converges in at most ``n`` steps for an ``n x n`` SPD matrix.
"""

from __future__ import annotations

import math
from typing import List, Optional, Sequence, Tuple


def _matvec(a: Sequence[Sequence[float]], x: Sequence[float]) -> List[float]:
    return [sum(aij * xj for aij, xj in zip(row, x)) for row in a]


def _dot(u: Sequence[float], v: Sequence[float]) -> float:
    return sum(ui * vi for ui, vi in zip(u, v))


def conjugate_gradient(
    a: Sequence[Sequence[float]],
    b: Sequence[float],
    x0: Optional[Sequence[float]] = None,
    tol: float = 1e-11,
    max_iter: Optional[int] = None,
) -> Tuple[List[float], int]:
    """Solve ``Ax = b`` for symmetric positive-definite ``A``.

    Returns:
        ``(solution, iterations)``.
    """
    n = len(b)
    x = list(x0) if x0 is not None else [0.0] * n
    ax = _matvec(a, x)
    r = [bi - axi for bi, axi in zip(b, ax)]
    p = r[:]
    rs_old = _dot(r, r)
    if math.sqrt(rs_old) < tol:
        return x, 0

    limit = max_iter if max_iter is not None else 2 * n
    for it in range(1, limit + 1):
        ap = _matvec(a, p)
        pap = _dot(p, ap)
        if pap <= 0.0:
            raise ValueError("Matrix is not positive definite")
        alpha = rs_old / pap
        x = [xi + alpha * pi for xi, pi in zip(x, p)]
        r = [ri - alpha * api for ri, api in zip(r, ap)]
        rs_new = _dot(r, r)
        if math.sqrt(rs_new) < tol:
            return x, it
        beta = rs_new / rs_old
        p = [ri + beta * pi for ri, pi in zip(r, p)]
        rs_old = rs_new

    return x, limit


if __name__ == "__main__":
    a = [[4.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]]
    b = [1.0, 2.0, 3.0]
    x, iters = conjugate_gradient(a, b)
    res = [sum(a[i][j] * x[j] for j in range(3)) - b[i] for i in range(3)]
    assert math.sqrt(sum(v * v for v in res)) < 1e-10
    assert iters <= 3
