"""Bellman-Ford single-source shortest path algorithm.

Supports negative edge weights and detects negative-weight cycles reachable
from the source vertex.

Time complexity: O(V * E)
Space complexity: O(V)
"""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Sequence, Tuple

Edge = Tuple[int, int, float]


def bellman_ford(
    num_vertices: int,
    edges: Sequence[Edge],
    source: int,
) -> Tuple[List[float], List[Optional[int]]]:
    """Compute shortest path distances from ``source`` in a directed graph.

    Args:
        num_vertices: Number of vertices indexed ``0..num_vertices-1``.
        edges: Sequence of ``(u, v, weight)`` directed edges.
        source: Source vertex index.

    Returns:
        ``(distances, predecessors)`` arrays of length ``num_vertices``.

    Raises:
        ValueError: If a negative-weight cycle is reachable from ``source``.
    """
    if not (0 <= source < num_vertices):
        raise ValueError("Source vertex out of range")

    dist: List[float] = [math.inf] * num_vertices
    pred: List[Optional[int]] = [None] * num_vertices
    dist[source] = 0.0

    for _ in range(num_vertices - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] < math.inf and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                pred[v] = u
                updated = True
        if not updated:
            break

    for u, v, w in edges:
        if dist[u] < math.inf and dist[u] + w < dist[v]:
            raise ValueError("Graph contains a negative-weight cycle reachable from source")

    return dist, pred


def reconstruct_path(pred: Sequence[Optional[int]], source: int, target: int) -> List[int]:
    """Reconstruct shortest path from ``source`` to ``target``."""
    path: List[int] = []
    cur: Optional[int] = target
    while cur is not None:
        path.append(cur)
        if cur == source:
            path.reverse()
            return path
        cur = pred[cur]
    return []


if __name__ == "__main__":
    edges = [
        (0, 1, 6.0),
        (0, 2, 7.0),
        (1, 2, 8.0),
        (1, 3, 5.0),
        (1, 4, -4.0),
        (2, 3, -3.0),
        (2, 4, 9.0),
        (3, 1, -2.0),
        (4, 3, 7.0),
        (4, 0, 2.0),
    ]
    d, p = bellman_ford(5, edges, 0)
    assert d == [0.0, 2.0, 7.0, 4.0, -2.0]
    assert reconstruct_path(p, 0, 4) == [0, 2, 3, 1, 4]

    neg_cycle = [(0, 1, 1.0), (1, 2, -2.0), (2, 0, -1.0)]
    try:
        bellman_ford(3, neg_cycle, 0)
        raise AssertionError("Expected ValueError for negative cycle")
    except ValueError:
        pass
