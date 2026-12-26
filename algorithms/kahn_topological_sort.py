"""Kahn's algorithm for topological sorting of a directed acyclic graph (DAG).

Maintains in-degree counts and repeatedly pops zero-in-degree vertices.
Detects cycles when fewer than ``|V|`` vertices are emitted.

Time complexity: O(V + E)
Space complexity: O(V + E)
"""

from __future__ import annotations

from collections import deque
from typing import Deque, Dict, List, Mapping, Sequence


def kahn_topological_sort(graph: Mapping[str, Sequence[str]]) -> List[str]:
    """Return a topological ordering of ``graph``.

    Args:
        graph: Directed adjacency list.

    Returns:
        List of nodes in valid topological order.

    Raises:
        ValueError: If the graph contains a directed cycle.
    """
    in_degree: Dict[str, int] = {node: 0 for node in graph}
    for node, neighbors in graph.items():
        for nxt in neighbors:
            in_degree[nxt] = in_degree.get(nxt, 0) + 1

    queue: Deque[str] = deque(sorted(node for node, deg in in_degree.items() if deg == 0))
    order: List[str] = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, ()):
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    if len(order) != len(in_degree):
        raise ValueError("Graph contains a cycle; topological sort is undefined")

    return order


if __name__ == "__main__":
    dag = {
        "compile": ["link", "lint"],
        "generate": ["compile"],
        "lint": ["package"],
        "link": ["test"],
        "test": ["package"],
        "package": [],
    }
    order = kahn_topological_sort(dag)
    pos = {name: i for i, name in enumerate(order)}
    assert len(order) == len(dag)
    for u, nbrs in dag.items():
        for v in nbrs:
            assert pos[u] < pos[v]

    cyclic = {"a": ["b"], "b": ["c"], "c": ["a"]}
    try:
        kahn_topological_sort(cyclic)
        raise AssertionError("Expected ValueError for cyclic graph")
    except ValueError:
        pass
