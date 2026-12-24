from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def bellman_ford(n: int, src: int, edges: List[Tuple[int, int, float]]) -> BfResult:
    dist = [float("inf")] * n
    dist[src] = 0.0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] < float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    neg = any(dist[u] < float("inf") and dist[u] + w < dist[v] for u, v, w in edges)
    return BfResult(has_neg_cycle=neg, distances=tuple(dist))
