"""Gauss-Legendre numerical quadrature with computed nodes and weights.

Finds roots of the Legendre polynomial P_n(x) on (-1, 1) using Newton-Raphson
iteration with cosine-based initial guesses and maps the quadrature rule to [a, b].

Exact for polynomials of degree up to 2n - 1.
"""

from __future__ import annotations

import math
from typing import Callable, List, Tuple


def _legendre_and_derivative(n: int, x: float) -> Tuple[float, float]:
    """Evaluate P_n(x) and P_n'(x) via three-term recurrence."""
    p0, p1 = 1.0, x
    for k in range(2, n + 1):
        p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
    dp = n * (x * p1 - p0) / (x * x - 1.0)
    return p1, dp


def gauss_legendre_nodes_weights(n: int, tol: float = 1e-15) -> Tuple[List[float], List[float]]:
    """Compute Gauss-Legendre nodes and weights on ``[-1, 1]`` for order ``n``."""
    if n < 1:
        raise ValueError("Order n must be >= 1")
    nodes = [0.0] * n
    weights = [0.0] * n
    m = (n + 1) // 2

    for i in range(m):
        x = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        for _ in range(100):
            p, dp = _legendre_and_derivative(n, x)
            dx = -p / dp
            x += dx
            if abs(dx) < tol:
                break
        _, dp = _legendre_and_derivative(n, x)
        w = 2.0 / ((1.0 - x * x) * dp * dp)
        nodes[i] = -x
        nodes[n - 1 - i] = x
        weights[i] = w
        weights[n - 1 - i] = w

    return nodes, weights


def gauss_legendre_integrate(
    func: Callable[[float], float],
    a: float,
    b: float,
    n: int = 8,
) -> float:
    """Integrate ``func`` over ``[a, b]`` using ``n``-point Gauss-Legendre rule."""
    nodes, weights = gauss_legendre_nodes_weights(n)
    half = 0.5 * (b - a)
    mid = 0.5 * (a + b)
    return half * sum(w * func(mid + half * x) for x, w in zip(nodes, weights))


if __name__ == "__main__":
    # Exact for polynomial of degree 2*4 - 1 = 7 with n = 4
    poly = lambda x: 3.0 * x**7 - 2.0 * x**4 + x**2 - 5.0
    exact = 3.0 * (2**8 - (-1)**8) / 8 - 2.0 * (2**5 - (-1)**5) / 5 + (2**3 - (-1)**3) / 3 - 5.0 * 3.0
    approx = gauss_legendre_integrate(poly, -1.0, 2.0, n=4)
    assert abs(approx - exact) < 1e-10
    assert abs(gauss_legendre_integrate(math.exp, 0.0, 1.0, n=6) - (math.e - 1.0)) < 1e-12
    assert abs(sum(gauss_legendre_nodes_weights(5)[1]) - 2.0) < 1e-14
