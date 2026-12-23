from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _euler_require_edges(
    n_vertices: int,
    edges: List[Tuple[int, int]],
) -> List[Tuple[int, int]]:
    if isinstance(n_vertices, bool) or not isinstance(n_vertices, int):
        raise ValidationError("n_vertices must be an integer")
    if n_vertices < 1:
        raise ValidationError("n_vertices must be positive")
    if not isinstance(edges, (list, tuple)):
        raise ValidationError("edges must be a sequence")
    cleaned: List[Tuple[int, int]] = []
    for edge in edges:
        if not isinstance(edge, (list, tuple)) or len(edge) != 2:
            raise ValidationError("each edge must be a (u, v) pair")
        u, v = edge
        for endpoint in (u, v):
            if isinstance(endpoint, bool) or not isinstance(endpoint, int):
                raise ValidationError("edge endpoints must be integers")
            if endpoint < 0 or endpoint >= n_vertices:
                raise ValidationError("edge endpoint out of range")
        cleaned.append((u, v))
    return cleaned


def euler_circuit(n_vertices: int, edges: List[Tuple[int, int]]) -> EulerCircuitResult:
    cleaned = _euler_require_edges(n_vertices, edges)
    edge_count = len(cleaned)
    if edge_count == 0:
        return EulerCircuitResult(circuit=(), edge_count=0, exists=True)
    adjacency: List[List[Tuple[int, int]]] = [[] for _ in range(n_vertices)]
    for edge_id, (u, v) in enumerate(cleaned):
        adjacency[u].append((v, edge_id))
        adjacency[v].append((u, edge_id))
    for vertex in range(n_vertices):
        if len(adjacency[vertex]) % 2 == 1:
            return EulerCircuitResult(circuit=(), edge_count=edge_count, exists=False)
    start = next(vertex for vertex in range(n_vertices) if adjacency[vertex])
    seen = [False] * n_vertices
    seen[start] = True
    queue = [start]
    for vertex in queue:
        for neighbor, _ in adjacency[vertex]:
            if not seen[neighbor]:
                seen[neighbor] = True
                queue.append(neighbor)
    for vertex in range(n_vertices):
        if adjacency[vertex] and not seen[vertex]:
            return EulerCircuitResult(circuit=(), edge_count=edge_count, exists=False)
    working = [list(entries) for entries in adjacency]
    used = [False] * edge_count
    stack = [start]
    circuit: List[int] = []
    while stack:
        vertex = stack[-1]
        moved = False
        while working[vertex]:
            neighbor, edge_id = working[vertex][-1]
            if used[edge_id]:
                working[vertex].pop()
                continue
            working[vertex].pop()
            used[edge_id] = True
            stack.append(neighbor)
            moved = True
            break
        if not moved:
            circuit.append(stack.pop())
    circuit.reverse()
    return EulerCircuitResult(
        circuit=tuple(circuit),
        edge_count=edge_count,
        exists=True,
    )
