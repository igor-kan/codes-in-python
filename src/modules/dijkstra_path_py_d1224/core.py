from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def dijkstra_route(n: int, src: int, dst: int, edges: List[Tuple[int, int, float]]) -> ShortestRoute:
    if n <= 0:
        raise ValidationError("n must be > 0")
    adj: List[List[Tuple[int, float]]] = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, float(w)))
    dist = [float("inf")] * n
    prev = [-1] * n
    dist[src] = 0.0
    pq: List[Tuple[float, int]] = [(0.0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        if u == dst:
            break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    if math.isinf(dist[dst]):
        return ShortestRoute(distance=float("inf"), path=())
    path: List[int] = []
    cur = dst
    while cur != -1:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    return ShortestRoute(distance=dist[dst], path=tuple(path))
