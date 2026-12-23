from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def pagerank_solve(n: int, edges: List[Tuple[int, int]], d: float = 0.85, max_iter: int = 80) -> RankVector:
    if n <= 0:
        raise ValidationError("graph must have >= 1 node")
    out_adj: List[List[int]] = [[] for _ in range(n)]
    for u, v in edges:
        out_adj[u].append(v)
    r = [1.0 / n] * n
    delta = 0.0
    for _ in range(max_iter):
        nxt = [(1.0 - d) / n] * n
        dangling = sum(r[u] for u in range(n) if not out_adj[u])
        add_d = d * dangling / n
        for i in range(n):
            nxt[i] += add_d
        for u in range(n):
            if out_adj[u]:
                share = d * r[u] / len(out_adj[u])
                for v in out_adj[u]:
                    nxt[v] += share
        delta = sum(abs(nxt[i] - r[i]) for i in range(n))
        r = nxt
        if delta < 1e-11:
            break
    return RankVector(scores=tuple(r), l1_delta=delta)
