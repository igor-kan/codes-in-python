"""Barycentric Lagrange polynomial interpolation.

Precomputes barycentric weights in O(n^2) so each evaluation runs in O(n)
with superior numerical stability compared to the naive Lagrange formula.
"""

from __future__ import annotations

from typing import List, Sequence


class BarycentricInterpolator:
    """Barycentric form Lagrange interpolator."""

    def __init__(self, xs: Sequence[float], ys: Sequence[float]) -> None:
        if len(xs) != len(ys) or not xs:
            raise ValueError("xs and ys must be non-empty and have equal length")
        self.xs: List[float] = list(xs)
        self.ys: List[float] = list(ys)
        n = len(xs)
        self.weights: List[float] = [1.0] * n
        for j in range(n):
            prod = 1.0
            xj = xs[j]
            for k in range(n):
                if k != j:
                    diff = xj - xs[k]
                    if diff == 0.0:
                        raise ValueError("All interpolation nodes xs must be distinct")
                    prod *= diff
            self.weights[j] = 1.0 / prod

    def __call__(self, x: float) -> float:
        """Evaluate the interpolating polynomial at ``x``."""
        num = 0.0
        den = 0.0
        for xj, yj, wj in zip(self.xs, self.ys, self.weights):
            if x == xj:
                return yj
            term = wj / (x - xj)
            num += term * yj
            den += term
        return num / den


if __name__ == "__main__":
    # Interpolate a cubic polynomial exactly from 4 points
    f = lambda x: 2.0 * x**3 - 3.0 * x**2 + 5.0 * x - 7.0
    xs = [-2.0, -0.5, 1.0, 3.0]
    interp = BarycentricInterpolator(xs, [f(x) for x in xs])

    for test_x in [-1.5, 0.0, 0.25, 1.0, 2.5, 4.0]:
        assert abs(interp(test_x) - f(test_x)) < 1e-11
