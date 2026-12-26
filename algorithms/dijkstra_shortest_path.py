"""Dijkstra's shortest path algorithm for non-negative weighted graphs.

Computes single-source shortest path distances and reconstructs paths using
a binary min-heap (``heapq``).

Time complexity: O((V + E) log V)
Space complexity: O(V + E)
"""

from __future__ import annotations

import heapq
import math
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

Graph = Mapping[str, Sequence[Tuple[str, float]]]


def dijkstra(
    graph: Graph,
    source: str,
) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """Compute shortest distances and predecessor map from ``source``.

    Args:
        graph: Adjacency list mapping each node to ``(neighbor, weight)`` pairs.
            All edge weights must be non-negative.
        source: Starting node identifier.

    Returns:
        A tuple ``(distances, predecessors)`` for all reachable nodes.

    Raises:
        ValueError: If any encountered edge weight is negative.
    """
    distances: Dict[str, float] = {node: math.inf for node in graph}
    predecessors: Dict[str, Optional[str]] = {node: None for node in graph}
    distances[source] = 0.0

    heap: List[Tuple[float, str]] = [(0.0, source)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances.get(node, math.inf):
            continue
        for neighbor, weight in graph.get(node, ()):
            if weight < 0:
                raise ValueError(f"Negative edge weight {weight} from {node} to {neighbor}")
            cand = dist + weight
            if cand < distances.get(neighbor, math.inf):
                distances[neighbor] = cand
                predecessors[neighbor] = node
                heapq.heappush(heap, (cand, neighbor))

    return distances, predecessors


def reconstruct_path(
    predecessors: Mapping[str, Optional[str]],
    source: str,
    target: str,
) -> List[str]:
    """Reconstruct shortest path from ``source`` to ``target`` using predecessors."""
    path: List[str] = []
    current: Optional[str] = target
    while current is not None:
        path.append(current)
        if current == source:
            path.reverse()
            return path
        current = predecessors.get(current)
    return []


if __name__ == "__main__":
    sample_graph: Dict[str, List[Tuple[str, float]]] = {
        "A": [("B", 4.0), ("C", 2.0)],
        "B": [("C", 1.0), ("D", 5.0)],
        "C": [("B", 1.0), ("D", 8.0), ("E", 10.0)],
        "D": [("E", 2.0), ("F", 6.0)],
        "E": [("F", 3.0)],
        "F": [],
        "Z": [],
    }
    dists, preds = dijkstra(sample_graph, "A")
    assert dists["A"] == 0.0
    assert dists["B"] == 3.0
    assert dists["C"] == 2.0
    assert dists["D"] == 8.0
    assert dists["E"] == 10.0
    assert dists["F"] == 13.0
    assert math.isinf(dists["Z"])
    assert reconstruct_path(preds, "A", "F") == ["A", "C", "B", "D", "E", "F"]
    assert reconstruct_path(preds, "A", "Z") == []
    try:
        dijkstra({"A": [("B", -1.0)], "B": []}, "A")
        raise AssertionError("Expected ValueError for negative weight")
    except ValueError:
        pass
