"""Natural cubic spline interpolation.

Constructs a C^2-continuous piecewise cubic polynomial interpolating strictly
increasing knots with zero second-derivative boundary conditions.

Build time: O(n)
Evaluation time: O(log n)
"""

from __future__ import annotations

import bisect
from typing import List, Sequence


class NaturalCubicSpline:
    """Natural cubic spline interpolator over strictly increasing x-knots."""

    def __init__(self, xs: Sequence[float], ys: Sequence[float]) -> None:
        n = len(xs)
        if n != len(ys) or n < 2:
            raise ValueError("xs and ys must have equal length >= 2")
        for i in range(n - 1):
            if xs[i] >= xs[i + 1]:
                raise ValueError("xs must be strictly increasing")

        self.xs: List[float] = list(xs)
        self.a: List[float] = list(ys)
        h = [xs[i + 1] - xs[i] for i in range(n - 1)]

        alpha = [0.0] * n
        for i in range(1, n - 1):
            alpha[i] = (
                3.0 / h[i] * (ys[i + 1] - ys[i])
                - 3.0 / h[i - 1] * (ys[i] - ys[i - 1])
            )

        l_vec = [1.0] * n
        mu = [0.0] * n
        z = [0.0] * n
        for i in range(1, n - 1):
            l_vec[i] = 2.0 * (xs[i + 1] - xs[i - 1]) - h[i - 1] * mu[i - 1]
            mu[i] = h[i] / l_vec[i]
            z[i] = (alpha[i] - h[i - 1] * z[i - 1]) / l_vec[i]

        self.b = [0.0] * (n - 1)
        self.c = [0.0] * n
        self.d = [0.0] * (n - 1)

        for j in range(n - 2, -1, -1):
            self.c[j] = z[j] - mu[j] * self.c[j + 1]
            self.b[j] = (
                (self.a[j + 1] - self.a[j]) / h[j]
                - h[j] * (self.c[j + 1] + 2.0 * self.c[j]) / 3.0
            )
            self.d[j] = (self.c[j + 1] - self.c[j]) / (3.0 * h[j])

    def __call__(self, x: float) -> float:
        """Evaluate the spline at ``x`` (clamped to end segments outside range)."""
        idx = bisect.bisect_right(self.xs, x) - 1
        idx = max(0, min(idx, len(self.xs) - 2))
        dx = x - self.xs[idx]
        return self.a[idx] + dx * (self.b[idx] + dx * (self.c[idx] + dx * self.d[idx]))


if __name__ == "__main__":
    import math

    xs = [i * math.pi / 4.0 for i in range(9)]
    ys = [math.sin(x) for x in xs]
    spline = NaturalCubicSpline(xs, ys)

    # Exact at knots
    for x, y in zip(xs, ys):
        assert abs(spline(x) - y) < 1e-12

    # Accurate between knots
    for k in range(1, 20):
        x = k * 0.3
        assert abs(spline(x) - math.sin(x)) < 5e-3
