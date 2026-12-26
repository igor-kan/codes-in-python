"""Edmonds-Karp algorithm for maximum flow in a directed capacitated network.

Specialization of Ford-Fulkerson that always chooses the shortest augmenting
path (in number of edges) via breadth-first search.

Time complexity: O(V * E^2)
Space complexity: O(V^2)
"""

from __future__ import annotations

from collections import deque
from typing import Deque, List, Optional, Sequence, Tuple


def edmonds_karp(
    num_vertices: int,
    edges: Sequence[Tuple[int, int, float]],
    source: int,
    sink: int,
) -> float:
    """Compute the maximum flow from ``source`` to ``sink``.

    Args:
        num_vertices: Number of vertices ``0..num_vertices-1``.
        edges: Directed edges ``(u, v, capacity)`` with non-negative capacities.
        source: Source vertex index.
        sink: Sink vertex index.

    Returns:
        Maximum flow value from ``source`` to ``sink``.
    """
    if source == sink:
        raise ValueError("Source and sink must be distinct")

    capacity: List[List[float]] = [[0.0] * num_vertices for _ in range(num_vertices)]
    adj: List[List[int]] = [[] for _ in range(num_vertices)]

    for u, v, cap in edges:
        if cap < 0:
            raise ValueError(f"Negative capacity {cap} on edge ({u}, {v})")
        if capacity[u][v] == 0.0 and capacity[v][u] == 0.0:
            adj[u].append(v)
            adj[v].append(u)
        capacity[u][v] += cap

    def bfs(parent: List[Optional[int]]) -> float:
        for i in range(num_vertices):
            parent[i] = None
        parent[source] = source
        queue: Deque[Tuple[int, float]] = deque([(source, float("inf"))])
        while queue:
            u, flow = queue.popleft()
            for v in adj[u]:
                if parent[v] is None and capacity[u][v] > 0.0:
                    parent[v] = u
                    new_flow = min(flow, capacity[u][v])
                    if v == sink:
                        return new_flow
                    queue.append((v, new_flow))
        return 0.0

    max_flow = 0.0
    parent: List[Optional[int]] = [None] * num_vertices
    while True:
        pushed = bfs(parent)
        if pushed == 0.0:
            break
        max_flow += pushed
        cur = sink
        while cur != source:
            prev = parent[cur]
            assert prev is not None
            capacity[prev][cur] -= pushed
            capacity[cur][prev] += pushed
            cur = prev

    return max_flow


if __name__ == "__main__":
    # Classic CLRS flow network with max flow 23
    network = [
        (0, 1, 16.0),
        (0, 2, 13.0),
        (1, 2, 10.0),
        (1, 3, 12.0),
        (2, 1, 4.0),
        (2, 4, 14.0),
        (3, 2, 9.0),
        (3, 5, 20.0),
        (4, 3, 7.0),
        (4, 5, 4.0),
    ]
    assert edmonds_karp(6, network, 0, 5) == 23.0
    assert edmonds_karp(2, [(0, 1, 5.0), (0, 1, 7.0)], 0, 1) == 12.0
