from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def dijkstra_path(
    adj: List[List[Tuple[int, int]]],
    source: int,
    target: int,
    banned_nodes: set,
    banned_edges: set,
) -> Optional[PathCost]:
    if source in banned_nodes or target in banned_nodes:
        return None
    n = len(adj)
    dist: List[Optional[int]] = [None] * n
    prev = [-1] * n
    dist[source] = 0
    heap: List[Tuple[int, int]] = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if dist[u] is not None and d > dist[u]:
            continue
        if u == target:
            break
        for v, w in adj[u]:
            if v in banned_nodes or (u, v) in banned_edges:
                continue
            nd = d + w
            if dist[v] is None or nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    if dist[target] is None:
        return None
    path: List[int] = []
    cur = target
    while cur != -1:
        path.append(cur)
        if cur == source:
            break
        cur = prev[cur]
    path.reverse()
    if not path or path[0] != source:
        return None
    return PathCost(path=path, cost=dist[target])


def yen_k_shortest(
    n: int,
    edges: List[Tuple[int, int, int]],
    source: int,
    target: int,
    k: int,
) -> List[PathCost]:
    if k <= 0:
        raise ValidationError("k must be positive")
    if source < 0 or source >= n or target < 0 or target >= n:
        raise ValidationError("source or target is outside the graph")
    weight: Dict[Tuple[int, int], int] = {}
    for u, v, w in edges:
        if u < 0 or u >= n or v < 0 or v >= n:
            raise ValidationError("edge endpoint is outside the graph")
        if w < 0:
            raise ValidationError("edge weights must be non-negative")
        key = (u, v)
        if key not in weight or w < weight[key]:
            weight[key] = w
    adj: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
    for (u, v), w in weight.items():
        adj[u].append((v, w))
    first = dijkstra_path(adj, source, target, set(), set())
    if first is None:
        return []
    result: List[PathCost] = [first]
    result_keys = {tuple(first.path)}
    candidates: Dict[Tuple[int, ...], PathCost] = {}
    while len(result) < k:
        previous = result[-1]
        for i in range(len(previous.path) - 1):
            spur_node = previous.path[i]
            root_path = previous.path[: i + 1]
            banned_edges = set()
            for accepted in result:
                if accepted.path[: i + 1] == root_path and len(accepted.path) > i + 1:
                    banned_edges.add((accepted.path[i], accepted.path[i + 1]))
            banned_nodes = set(root_path[:-1])
            spur = dijkstra_path(adj, spur_node, target, banned_nodes, banned_edges)
            if spur is None:
                continue
            total_path = root_path[:-1] + spur.path
            key = tuple(total_path)
            if key in result_keys or key in candidates:
                continue
            total = sum(weight[(total_path[j], total_path[j + 1])]
                        for j in range(len(total_path) - 1))
            candidates[key] = PathCost(path=total_path, cost=total)
        if not candidates:
            break
        best_key = min(candidates, key=lambda kk: (candidates[kk].cost, kk))
        best = candidates.pop(best_key)
        result.append(best)
        result_keys.add(best_key)
    return result


def brute_path_costs(
    n: int,
    edges: List[Tuple[int, int, int]],
    source: int,
    target: int,
) -> List[int]:
    weight: Dict[Tuple[int, int], int] = {}
    for u, v, w in edges:
        key = (u, v)
        if key not in weight or w < weight[key]:
            weight[key] = w
    adj: List[List[int]] = [[] for _ in range(n)]
    for (u, v) in weight:
        adj[u].append(v)
    costs: List[int] = []
    def walk(u: int, visited: set, total: int) -> None:
        if u == target:
            costs.append(total)
            return
        for v in adj[u]:
            if v not in visited:
                visited.add(v)
                walk(v, visited, total + weight[(u, v)])
                visited.remove(v)
    walk(source, {source}, 0)
    return sorted(costs)
