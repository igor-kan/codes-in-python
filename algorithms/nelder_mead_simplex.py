"""Nelder-Mead simplex derivative-free optimization algorithm.

Minimizes an ``n``-dimensional scalar objective using reflection, expansion,
contraction, and shrink transformations of an ``(n + 1)``-vertex simplex.
"""

from __future__ import annotations

import math
from typing import Callable, List, Sequence, Tuple


def nelder_mead(
    func: Callable[[List[float]], float],
    x0: Sequence[float],
    step: float = 0.5,
    tol: float = 1e-8,
    max_iter: int = 2000,
) -> Tuple[List[float], float]:
    """Minimize ``func`` starting from initial guess ``x0``."""
    n = len(x0)
    alpha, gamma, rho, sigma = 1.0, 2.0, 0.5, 0.5

    simplex: List[List[float]] = [list(x0)]
    for i in range(n):
        v = list(x0)
        v[i] += step if abs(v[i]) < 1e-8 else step * abs(v[i])
        simplex.append(v)

    values: List[float] = [func(v) for v in simplex]

    for _ in range(max_iter):
        order = sorted(range(n + 1), key=lambda i: values[i])
        simplex = [simplex[i] for i in order]
        values = [values[i] for i in order]

        spread = max(abs(values[i] - values[0]) for i in range(1, n + 1))
        if spread < tol:
            break

        centroid = [sum(simplex[i][j] for i in range(n)) / n for j in range(n)]
        xr = [centroid[j] + alpha * (centroid[j] - simplex[-1][j]) for j in range(n)]
        fr = func(xr)

        if values[0] <= fr < values[-2]:
            simplex[-1], values[-1] = xr, fr
        elif fr < values[0]:
            xe = [centroid[j] + gamma * (xr[j] - centroid[j]) for j in range(n)]
            fe = func(xe)
            if fe < fr:
                simplex[-1], values[-1] = xe, fe
            else:
                simplex[-1], values[-1] = xr, fr
        else:
            xc = [centroid[j] + rho * (simplex[-1][j] - centroid[j]) for j in range(n)]
            fc = func(xc)
            if fc < values[-1]:
                simplex[-1], values[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    simplex[i] = [
                        simplex[0][j] + sigma * (simplex[i][j] - simplex[0][j])
                        for j in range(n)
                    ]
                    values[i] = func(simplex[i])

    return simplex[0], values[0]


if __name__ == "__main__":
    # Rosenbrock function minimum at (1, 1) with f = 0
    rosenbrock = lambda x: (1.0 - x[0]) ** 2 + 100.0 * (x[1] - x[0] ** 2) ** 2
    x_opt, f_opt = nelder_mead(rosenbrock, [-1.2, 1.0], tol=1e-12, max_iter=3000)
    assert f_opt < 1e-8
    assert math.hypot(x_opt[0] - 1.0, x_opt[1] - 1.0) < 1e-4
