"""Floyd-Warshall all-pairs shortest path algorithm.

Computes shortest path distances and next-hop matrix for all vertex pairs,
handling negative weights (without negative cycles).

Time complexity: O(V^3)
Space complexity: O(V^2)
"""

from __future__ import annotations

import math
from typing import List, Optional, Sequence, Tuple


def floyd_warshall(
    num_vertices: int,
    edges: Sequence[Tuple[int, int, float]],
) -> Tuple[List[List[float]], List[List[Optional[int]]]]:
    """Compute all-pairs shortest paths via dynamic programming.

    Args:
        num_vertices: Number of vertices ``0..num_vertices-1``.
        edges: Directed edges ``(u, v, weight)``.

    Returns:
        ``(dist, next_hop)`` matrices.

    Raises:
        ValueError: If a negative-weight cycle exists in the graph.
    """
    dist: List[List[float]] = [
        [0.0 if i == j else math.inf for j in range(num_vertices)]
        for i in range(num_vertices)
    ]
    nxt: List[List[Optional[int]]] = [
        [i if i == j else None for j in range(num_vertices)]
        for i in range(num_vertices)
    ]

    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            nxt[u][v] = v

    for k in range(num_vertices):
        dk = dist[k]
        for i in range(num_vertices):
            dik = dist[i][k]
            if math.isinf(dik):
                continue
            di = dist[i]
            ni = nxt[i]
            for j in range(num_vertices):
                cand = dik + dk[j]
                if cand < di[j]:
                    di[j] = cand
                    ni[j] = ni[k]

    for i in range(num_vertices):
        if dist[i][i] < 0.0:
            raise ValueError(f"Negative-weight cycle detected through vertex {i}")

    return dist, nxt


def reconstruct_path(nxt: Sequence[Sequence[Optional[int]]], u: int, v: int) -> List[int]:
    """Reconstruct shortest path from ``u`` to ``v`` using the ``next_hop`` matrix."""
    if nxt[u][v] is None:
        return []
    path = [u]
    while u != v:
        step = nxt[u][v]
        if step is None:
            return []
        u = step
        path.append(u)
    return path


if __name__ == "__main__":
    edges = [(0, 1, 3.0), (0, 3, 7.0), (1, 0, 8.0), (1, 2, 2.0), (2, 0, 5.0), (2, 3, 1.0), (3, 0, 2.0)]
    dist, nxt = floyd_warshall(4, edges)
    assert dist[0] == [0.0, 3.0, 5.0, 6.0]
    assert dist[1] == [5.0, 0.0, 2.0, 3.0]
    assert dist[2] == [3.0, 6.0, 0.0, 1.0]
    assert dist[3] == [2.0, 5.0, 7.0, 0.0]
    assert reconstruct_path(nxt, 0, 3) == [0, 1, 2, 3]
    assert reconstruct_path(nxt, 3, 2) == [3, 0, 1, 2]
