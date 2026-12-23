from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _prim_require_graph(
    n_vertices: int,
    edges: List[Tuple[int, int, int]],
) -> List[Tuple[int, int, int]]:
    if isinstance(n_vertices, bool) or not isinstance(n_vertices, int):
        raise ValidationError("n_vertices must be an integer")
    if n_vertices < 1:
        raise ValidationError("n_vertices must be positive")
    if not isinstance(edges, (list, tuple)):
        raise ValidationError("edges must be a sequence")
    cleaned: List[Tuple[int, int, int]] = []
    for edge in edges:
        if not isinstance(edge, (list, tuple)) or len(edge) != 3:
            raise ValidationError("each edge must be a (u, v, weight) triple")
        u, v, weight = edge
        for endpoint in (u, v):
            if isinstance(endpoint, bool) or not isinstance(endpoint, int):
                raise ValidationError("edge endpoints must be integers")
            if endpoint < 0 or endpoint >= n_vertices:
                raise ValidationError("edge endpoint out of range")
        if isinstance(weight, bool) or not isinstance(weight, int):
            raise ValidationError("edge weights must be integers")
        cleaned.append((u, v, weight))
    return cleaned


def prim_mst(n_vertices: int, edges: List[Tuple[int, int, int]]) -> MstResult:
    cleaned = _prim_require_graph(n_vertices, edges)
    adjacency: List[List[Tuple[int, int]]] = [[] for _ in range(n_vertices)]
    for u, v, weight in cleaned:
        adjacency[u].append((weight, v))
        adjacency[v].append((weight, u))
    visited = [False] * n_vertices
    selected: List[Tuple[int, int, int]] = []
    total_weight = 0
    components = 0
    for start in range(n_vertices):
        if visited[start]:
            continue
        components += 1
        visited[start] = True
        heap: List[Tuple[int, int, int]] = []
        for weight, neighbor in adjacency[start]:
            heapq.heappush(heap, (weight, start, neighbor))
        while heap:
            weight, u, v = heapq.heappop(heap)
            if visited[v]:
                continue
            visited[v] = True
            selected.append((u, v, weight))
            total_weight += weight
            for next_weight, neighbor in adjacency[v]:
                if not visited[neighbor]:
                    heapq.heappush(heap, (next_weight, v, neighbor))
    return MstResult(
        total_weight=total_weight,
        edges=tuple(selected),
        connected=(components == 1),
    )
