"""Multivariate Newton-Raphson solver for nonlinear systems ``F(x) = 0``.

Uses central finite-difference Jacobian approximation (when an analytic Jacobian
is not supplied) and Gaussian elimination with partial pivoting per iteration.
"""

from __future__ import annotations

import math
from typing import Callable, List, Optional, Sequence


def _solve_linear(a: List[List[float]], b: List[float]) -> List[float]:
    n = len(b)
    mat = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(mat[r][col]))
        if abs(mat[pivot][col]) < 1e-15:
            raise ValueError("Singular Jacobian encountered")
        mat[col], mat[pivot] = mat[pivot], mat[col]
        pv = mat[col][col]
        for j in range(col, n + 1):
            mat[col][j] /= pv
        for r in range(n):
            if r != col:
                factor = mat[r][col]
                for j in range(col, n + 1):
                    mat[r][j] -= factor * mat[col][j]
    return [mat[i][n] for i in range(n)]


def _finite_diff_jacobian(
    func: Callable[[List[float]], List[float]],
    x: List[float],
    eps: float = 1e-7,
) -> List[List[float]]:
    n = len(x)
    jac = [[0.0] * n for _ in range(n)]
    for j in range(n):
        step = eps * max(1.0, abs(x[j]))
        xp = x[:]
        xm = x[:]
        xp[j] += step
        xm[j] -= step
        fp = func(xp)
        fm = func(xm)
        for i in range(n):
            jac[i][j] = (fp[i] - fm[i]) / (2.0 * step)
    return jac


def newton_system(
    func: Callable[[List[float]], List[float]],
    x0: Sequence[float],
    jacobian: Optional[Callable[[List[float]], List[List[float]]]] = None,
    tol: float = 1e-11,
    max_iter: int = 50,
) -> List[float]:
    """Solve ``func(x) = 0`` starting from ``x0``."""
    x = list(x0)
    for _ in range(max_iter):
        fx = func(x)
        if math.sqrt(sum(v * v for v in fx)) < tol:
            return x
        jac = jacobian(x) if jacobian is not None else _finite_diff_jacobian(func, x)
        delta = _solve_linear(jac, [-v for v in fx])
        x = [xi + di for xi, di in zip(x, delta)]
        if math.sqrt(sum(di * di for di in delta)) < tol:
            return x
    raise RuntimeError("Newton-Raphson system solver did not converge")


if __name__ == "__main__":
    # Intersection of circle x^2 + y^2 = 4 and hyperbola x*y = 1 in first quadrant
    def system(v: List[float]) -> List[float]:
        return [v[0] ** 2 + v[1] ** 2 - 4.0, v[0] * v[1] - 1.0]

    sol = newton_system(system, [2.0, 0.5])
    res = system(sol)
    assert math.hypot(res[0], res[1]) < 1e-11
    assert abs(sol[0] - (math.sqrt(6.0) + math.sqrt(2.0)) / 2.0) < 1e-10
    assert abs(sol[1] - (math.sqrt(6.0) - math.sqrt(2.0)) / 2.0) < 1e-10
