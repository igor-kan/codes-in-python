"""Hierholzer's algorithm for finding an Eulerian path or circuit in a directed graph.

Constructs a trail traversing every directed edge exactly once when degree
conditions are satisfied.

Time complexity: O(V + E)
Space complexity: O(V + E)
"""

from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Tuple


def hierholzer_eulerian_path(edges: Sequence[Tuple[int, int]]) -> Optional[List[int]]:
    """Return an Eulerian path visiting every directed edge once, or ``None``.

    Args:
        edges: Sequence of directed edges ``(u, v)``.

    Returns:
        Vertex sequence of length ``len(edges) + 1`` if an Eulerian path exists,
        otherwise ``None``.
    """
    if not edges:
        return []

    adj: Dict[int, List[int]] = {}
    in_deg: Dict[int, int] = {}
    out_deg: Dict[int, int] = {}
    nodes = set()

    for u, v in edges:
        adj.setdefault(u, []).append(v)
        out_deg[u] = out_deg.get(u, 0) + 1
        in_deg[v] = in_deg.get(v, 0) + 1
        nodes.add(u)
        nodes.add(v)

    for nbrs in adj.values():
        nbrs.sort(reverse=True)

    start_candidates = []
    end_candidates = []
    for node in nodes:
        diff = out_deg.get(node, 0) - in_deg.get(node, 0)
        if diff == 1:
            start_candidates.append(node)
        elif diff == -1:
            end_candidates.append(node)
        elif diff != 0:
            return None

    if len(start_candidates) == 1 and len(end_candidates) == 1:
        start = start_candidates[0]
    elif not start_candidates and not end_candidates:
        start = edges[0][0]
    else:
        return None

    stack = [start]
    path: List[int] = []
    while stack:
        v = stack[-1]
        nbrs = adj.get(v)
        if nbrs:
            stack.append(nbrs.pop())
        else:
            path.append(stack.pop())

    if len(path) != len(edges) + 1:
        return None

    path.reverse()
    return path


if __name__ == "__main__":
    circuit_edges = [(0, 1), (1, 2), (2, 0), (0, 3), (3, 0)]
    circuit = hierholzer_eulerian_path(circuit_edges)
    assert circuit is not None
    assert len(circuit) == len(circuit_edges) + 1
    assert circuit[0] == circuit[-1]
    assert sorted(zip(circuit, circuit[1:])) == sorted(circuit_edges)

    trail_edges = [(1, 2), (2, 3), (3, 1), (1, 4)]
    trail = hierholzer_eulerian_path(trail_edges)
    assert trail is not None and trail[0] == 1 and trail[-1] == 4
    assert sorted(zip(trail, trail[1:])) == sorted(trail_edges)

    assert hierholzer_eulerian_path([(0, 1), (2, 3)]) is None
