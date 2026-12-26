"""Exact 2D line segment intersection test using orientation predicates."""

from __future__ import annotations

from typing import Tuple

Point2D = Tuple[float, float]


def _orientation(p: Point2D, q: Point2D, r: Point2D, eps: float = 1e-12) -> int:
    val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
    if abs(val) <= eps:
        return 0
    return 1 if val > 0.0 else 2


def _on_segment(p: Point2D, q: Point2D, r: Point2D, eps: float = 1e-12) -> bool:
    return (
        min(p[0], r[0]) - eps <= q[0] <= max(p[0], r[0]) + eps
        and min(p[1], r[1]) - eps <= q[1] <= max(p[1], r[1]) + eps
    )


def segments_intersect(p1: Point2D, q1: Point2D, p2: Point2D, q2: Point2D) -> bool:
    """Return ``True`` if closed segments ``p1-q1`` and ``p2-q2`` intersect."""
    o1 = _orientation(p1, q1, p2)
    o2 = _orientation(p1, q1, q2)
    o3 = _orientation(p2, q2, p1)
    o4 = _orientation(p2, q2, q1)

    if o1 != o2 and o3 != o4:
        return True
    if o1 == 0 and _on_segment(p1, p2, q1):
        return True
    if o2 == 0 and _on_segment(p1, q2, q1):
        return True
    if o3 == 0 and _on_segment(p2, p1, q2):
        return True
    if o4 == 0 and _on_segment(p2, q1, q2):
        return True
    return False


if __name__ == "__main__":
    assert segments_intersect((0.0, 0.0), (4.0, 4.0), (0.0, 4.0), (4.0, 0.0))
    assert not segments_intersect((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
    # Collinear overlapping
    assert segments_intersect((0.0, 0.0), (5.0, 0.0), (3.0, 0.0), (8.0, 0.0))
    # Collinear disjoint
    assert not segments_intersect((0.0, 0.0), (2.0, 0.0), (3.0, 0.0), (5.0, 0.0))
    # Endpoint touching
    assert segments_intersect((0.0, 0.0), (2.0, 2.0), (2.0, 2.0), (4.0, 0.0))
