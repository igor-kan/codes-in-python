"""k-D tree with exact nearest-neighbor search in arbitrary dimension ``k``."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

Point = Tuple[float, ...]


@dataclass
class _KDNode:
    point: Point
    axis: int
    left: Optional[_KDNode] = None
    right: Optional[_KDNode] = None


class KDTree:
    """Balanced k-D tree supporting exact Euclidean nearest-neighbor queries."""

    def __init__(self, points: Sequence[Sequence[float]]) -> None:
        if not points:
            raise ValueError("points must be non-empty")
        self.dim = len(points[0])
        pts = [tuple(float(c) for c in p) for p in points]
        self.root = self._build(pts, depth=0)

    def _build(self, pts: List[Point], depth: int) -> Optional[_KDNode]:
        if not pts:
            return None
        axis = depth % self.dim
        pts.sort(key=lambda p: p[axis])
        mid = len(pts) // 2
        return _KDNode(
            point=pts[mid],
            axis=axis,
            left=self._build(pts[:mid], depth + 1),
            right=self._build(pts[mid + 1 :], depth + 1),
        )

    def nearest(self, target: Sequence[float]) -> Tuple[Point, float]:
        """Return ``(closest_point, euclidean_distance)`` to ``target``."""
        best_pt: Optional[Point] = None
        best_dist_sq = math.inf

        def search(node: Optional[_KDNode]) -> None:
            nonlocal best_pt, best_dist_sq
            if node is None:
                return
            dist_sq = sum((a - b) ** 2 for a, b in zip(node.point, target))
            if dist_sq < best_dist_sq:
                best_dist_sq = dist_sq
                best_pt = node.point

            diff = target[node.axis] - node.point[node.axis]
            first, second = (node.left, node.right) if diff < 0.0 else (node.right, node.left)
            search(first)
            if diff * diff < best_dist_sq:
                search(second)

        search(self.root)
        assert best_pt is not None
        return best_pt, math.sqrt(best_dist_sq)


if __name__ == "__main__":
    import random

    rng = random.Random(123)
    pts = [(rng.uniform(-10, 10), rng.uniform(-10, 10), rng.uniform(-10, 10)) for _ in range(100)]
    tree = KDTree(pts)
    for _ in range(25):
        query = (rng.uniform(-10, 10), rng.uniform(-10, 10), rng.uniform(-10, 10))
        kd_pt, kd_dist = tree.nearest(query)
        brute_pt = min(pts, key=lambda p: math.sqrt(sum((a - b) ** 2 for a, b in zip(p, query))))
        brute_dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(brute_pt, query)))
        assert abs(kd_dist - brute_dist) < 1e-12
        assert kd_pt == brute_pt
