"""Gauss-Seidel and Successive Over-Relaxation (SOR) iterative linear solver.

When ``omega = 1.0``, SOR reduces to classical Gauss-Seidel iteration.
Converges for strictly diagonally dominant or symmetric positive-definite
matrices when ``0 < omega < 2``.
"""

from __future__ import annotations

import math
from typing import List, Optional, Sequence, Tuple


def sor_solve(
    a: Sequence[Sequence[float]],
    b: Sequence[float],
    omega: float = 1.0,
    x0: Optional[Sequence[float]] = None,
    tol: float = 1e-10,
    max_iter: int = 5000,
) -> Tuple[List[float], int]:
    """Solve ``Ax = b`` using Successive Over-Relaxation."""
    if not (0.0 < omega < 2.0):
        raise ValueError("Relaxation factor omega must satisfy 0 < omega < 2")
    n = len(b)
    x = list(x0) if x0 is not None else [0.0] * n

    for it in range(1, max_iter + 1):
        for i in range(n):
            if abs(a[i][i]) < 1e-15:
                raise ValueError(f"Zero diagonal entry at row {i}")
            sigma = sum(a[i][j] * x[j] for j in range(n) if j != i)
            gs_val = (b[i] - sigma) / a[i][i]
            x[i] = (1.0 - omega) * x[i] + omega * gs_val

        res_norm = math.sqrt(
            sum((sum(a[i][j] * x[j] for j in range(n)) - b[i]) ** 2 for i in range(n))
        )
        if res_norm < tol:
            return x, it

    raise RuntimeError("SOR did not converge within max_iter")


if __name__ == "__main__":
    a = [[4.0, -1.0, 0.0, 0.0], [-1.0, 4.0, -1.0, 0.0], [0.0, -1.0, 4.0, -1.0], [0.0, 0.0, -1.0, 3.0]]
    b = [15.0, 10.0, 10.0, 10.0]
    x_gs, it_gs = sor_solve(a, b, omega=1.0)
    x_sor, it_sor = sor_solve(a, b, omega=1.15)
    for xg, xs in zip(x_gs, x_sor):
        assert abs(xg - xs) < 1e-9
    assert it_sor <= it_gs
