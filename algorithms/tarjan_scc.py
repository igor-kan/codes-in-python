"""Tarjan's algorithm for strongly connected components (SCCs).

Performs a single depth-first search tracking discovery indices and low-link
values on an active stack to extract SCCs in reverse topological order.

Time complexity: O(V + E)
Space complexity: O(V)
"""

from __future__ import annotations

from typing import Dict, List, Mapping, Sequence, Set


def tarjan_scc(graph: Mapping[int, Sequence[int]]) -> List[List[int]]:
    """Find all strongly connected components of a directed graph.

    Args:
        graph: Adjacency list mapping vertex id to list of outgoing neighbors.

    Returns:
        List of SCCs (each a sorted list of vertices), in reverse topological order.
    """
    index_counter = 0
    indices: Dict[int, int] = {}
    lowlink: Dict[int, int] = {}
    on_stack: Set[int] = set()
    stack: List[int] = []
    sccs: List[List[int]] = []

    def strongconnect(v: int) -> None:
        nonlocal index_counter
        indices[v] = index_counter
        lowlink[v] = index_counter
        index_counter += 1
        stack.append(v)
        on_stack.add(v)

        for w in graph.get(v, ()):
            if w not in indices:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], indices[w])

        if lowlink[v] == indices[v]:
            component: List[int] = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                component.append(w)
                if w == v:
                    break
            component.sort()
            sccs.append(component)

    for node in graph:
        if node not in indices:
            strongconnect(node)

    return sccs


if __name__ == "__main__":
    g = {
        0: [1],
        1: [2],
        2: [0],
        3: [1, 2, 4],
        4: [3, 5],
        5: [2, 6],
        6: [5],
        7: [4, 6, 7],
    }
    components = sorted(tarjan_scc(g))
    assert components == [[0, 1, 2], [3, 4], [5, 6], [7]]
    assert tarjan_scc({0: [], 1: []}) == [[0], [1]]
