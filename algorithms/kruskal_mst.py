"""Kruskal's minimum spanning tree (MST) algorithm using Disjoint Set Union.

Sorts edges by weight and greedily adds edges that connect distinct components.

Time complexity: O(E log E)
Space complexity: O(V)
"""

from __future__ import annotations

from typing import List, Sequence, Tuple

WeightedEdge = Tuple[int, int, float]


class _DSU:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal_mst(num_vertices: int, edges: Sequence[WeightedEdge]) -> Tuple[float, List[WeightedEdge]]:
    """Compute a minimum spanning tree (or forest) of an undirected graph.

    Args:
        num_vertices: Number of vertices ``0..num_vertices-1``.
        edges: Undirected weighted edges ``(u, v, weight)``.

    Returns:
        ``(total_weight, mst_edges)``.
    """
    dsu = _DSU(num_vertices)
    mst: List[WeightedEdge] = []
    total_weight = 0.0

    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            mst.append((u, v, w))
            total_weight += w
            if len(mst) == num_vertices - 1:
                break

    return total_weight, mst


if __name__ == "__main__":
    edges = [
        (0, 1, 4.0),
        (0, 2, 1.0),
        (1, 2, 2.0),
        (1, 3, 5.0),
        (2, 3, 8.0),
        (2, 4, 10.0),
        (3, 4, 2.0),
        (3, 5, 6.0),
        (4, 5, 3.0),
    ]
    total, mst = kruskal_mst(6, edges)
    assert len(mst) == 5
    assert total == 13.0
