"""Romberg numerical integration using Richardson extrapolation.

Accelerates convergence of the composite trapezoidal rule by systematically
eliminating even-order error terms from the Euler-Maclaurin expansion.

Convergence: O(h^(2k)) at table level k.
"""

from __future__ import annotations

import math
from typing import Callable, List


def romberg_integrate(
    func: Callable[[float], float],
    a: float,
    b: float,
    max_steps: int = 10,
    tol: float = 1e-12,
) -> float:
    """Approximate the definite integral of ``func`` over ``[a, b]``.

    Args:
        func: Integrand function accepting a float and returning a float.
        a: Lower integration bound.
        b: Upper integration bound.
        max_steps: Maximum number of halving refinements.
        tol: Absolute convergence tolerance on consecutive diagonal entries.

    Returns:
        Estimated value of ``∫_a^b func(x) dx``.
    """
    if a == b:
        return 0.0
    if max_steps < 1:
        raise ValueError("max_steps must be >= 1")

    table: List[List[float]] = [[0.5 * (b - a) * (func(a) + func(b))]]

    for i in range(1, max_steps + 1):
        h = (b - a) / (2**i)
        odd_sum = sum(func(a + (2 * k - 1) * h) for k in range(1, 2 ** (i - 1) + 1))
        row: List[float] = [0.5 * table[i - 1][0] + h * odd_sum]
        for j in range(1, i + 1):
            factor = 4.0**j
            row.append(row[j - 1] + (row[j - 1] - table[i - 1][j - 1]) / (factor - 1.0))
        table.append(row)
        if abs(row[i] - table[i - 1][i - 1]) < tol:
            return row[i]

    return table[-1][-1]


if __name__ == "__main__":
    assert abs(romberg_integrate(math.sin, 0.0, math.pi) - 2.0) < 1e-12
    assert abs(romberg_integrate(math.exp, 0.0, 1.0) - (math.e - 1.0)) < 1e-12
    val = romberg_integrate(lambda x: 4.0 / (1.0 + x * x), 0.0, 1.0)
    assert abs(val - math.pi) < 1e-12
    assert romberg_integrate(math.cos, 2.0, 2.0) == 0.0
