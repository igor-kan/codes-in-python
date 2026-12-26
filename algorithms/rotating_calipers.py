"""Rotating calipers algorithm for computing the diameter of a convex polygon.

Finds the farthest pair of vertices on a counter-clockwise convex polygon in
linear time relative to the hull size.

Time complexity: O(h) where ``h`` is the number of hull vertices.
"""

from __future__ import annotations

import math
from typing import Sequence, Tuple

Point2D = Tuple[float, float]


def _dist_sq(a: Point2D, b: Point2D) -> float:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def _area2(a: Point2D, b: Point2D, c: Point2D) -> float:
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))


def polygon_diameter(hull: Sequence[Point2D]) -> Tuple[float, Point2D, Point2D]:
    """Return ``(diameter, p1, p2)`` for a CCW-ordered convex polygon."""
    n = len(hull)
    if n == 0:
        raise ValueError("Polygon must be non-empty")
    if n == 1:
        return 0.0, hull[0], hull[0]
    if n == 2:
        return math.sqrt(_dist_sq(hull[0], hull[1])), hull[0], hull[1]

    best_sq = 0.0
    best_pair = (hull[0], hull[1])
    j = 1
    for i in range(n):
        ni = (i + 1) % n
        while _area2(hull[i], hull[ni], hull[(j + 1) % n]) > _area2(hull[i], hull[ni], hull[j]):
            j = (j + 1) % n
        for candidate in ((i, j), (ni, j)):
            d_sq = _dist_sq(hull[candidate[0]], hull[candidate[1]])
            if d_sq > best_sq:
                best_sq = d_sq
                best_pair = (hull[candidate[0]], hull[candidate[1]])

    return math.sqrt(best_sq), best_pair[0], best_pair[1]


if __name__ == "__main__":
    square = [(0.0, 0.0), (3.0, 0.0), (3.0, 4.0), (0.0, 4.0)]
    diam, p1, p2 = polygon_diameter(square)
    assert abs(diam - 5.0) < 1e-12
    assert {p1, p2} in ({(0.0, 0.0), (3.0, 4.0)}, {(3.0, 0.0), (0.0, 4.0)})

    # Regular octagon inscribed in unit circle has diameter 2.0
    octagon = [(math.cos(2 * math.pi * k / 8), math.sin(2 * math.pi * k / 8)) for k in range(8)]
    assert abs(polygon_diameter(octagon)[0] - 2.0) < 1e-12
