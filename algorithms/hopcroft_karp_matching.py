"""Hopcroft-Karp algorithm for maximum cardinality bipartite matching.

Uses alternating BFS to layer shortest augmenting paths and DFS to find a
maximal set of vertex-disjoint augmenting paths in each phase.

Time complexity: O(E * sqrt(V))
Space complexity: O(V + E)
"""

from __future__ import annotations

from collections import deque
from typing import Deque, Dict, List, Mapping, Optional, Sequence, Tuple


def hopcroft_karp(
    left_nodes: Sequence[int],
    adj: Mapping[int, Sequence[int]],
) -> List[Tuple[int, int]]:
    """Compute a maximum bipartite matching.

    Args:
        left_nodes: Vertices on the left side of the bipartition.
        adj: Adjacency list mapping each left node to right-side neighbors.

    Returns:
        List of matched ``(left, right)`` pairs.
    """
    pair_left: Dict[int, Optional[int]] = {u: None for u in left_nodes}
    pair_right: Dict[int, Optional[int]] = {}
    dist: Dict[int, int] = {}
    inf = 10**18

    def bfs() -> bool:
        queue: Deque[int] = deque()
        found = False
        for u in left_nodes:
            if pair_left[u] is None:
                dist[u] = 0
                queue.append(u)
            else:
                dist[u] = inf

        while queue:
            u = queue.popleft()
            for v in adj.get(u, ()):
                matched_u = pair_right.get(v)
                if matched_u is None:
                    found = True
                elif dist[matched_u] == inf:
                    dist[matched_u] = dist[u] + 1
                    queue.append(matched_u)
        return found

    def dfs(u: int) -> bool:
        for v in adj.get(u, ()):
            matched_u = pair_right.get(v)
            if matched_u is None or (dist[matched_u] == dist[u] + 1 and dfs(matched_u)):
                pair_left[u] = v
                pair_right[v] = u
                return True
        dist[u] = inf
        return False

    while bfs():
        for u in left_nodes:
            if pair_left[u] is None:
                dfs(u)

    return [(u, v) for u, v in pair_left.items() if v is not None]


if __name__ == "__main__":
    graph = {
        0: [0, 1],
        1: [0, 2],
        2: [1],
        3: [2, 3],
    }
    matching = hopcroft_karp([0, 1, 2, 3], graph)
    assert len(matching) == 4
    assert len({u for u, _ in matching}) == 4
    assert len({v for _, v in matching}) == 4

    bottleneck = {0: [0], 1: [0], 2: [0]}
    assert len(hopcroft_karp([0, 1, 2], bottleneck)) == 1
