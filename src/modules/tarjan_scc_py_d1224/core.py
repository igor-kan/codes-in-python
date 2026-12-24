from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def kosaraju_scc(n: int, edges: List[Tuple[int, int]]) -> SccPartition:
    g: List[List[int]] = [[] for _ in range(n)]
    rg: List[List[int]] = [[] for _ in range(n)]
    for u, v in edges:
        g[u].append(v)
        rg[v].append(u)
    vis = [False] * n
    order: List[int] = []
    def dfs1(u: int) -> None:
        vis[u] = True
        for v in g[u]:
            if not vis[v]:
                dfs1(v)
        order.append(u)
    for i in range(n):
        if not vis[i]:
            dfs1(i)
    comp = [-1] * n
    cid = 0
    for u in reversed(order):
        if comp[u] == -1:
            st = [u]
            comp[u] = cid
            while st:
                cur = st.pop()
                for nxt in rg[cur]:
                    if comp[nxt] == -1:
                        comp[nxt] = cid
                        st.append(nxt)
            cid += 1
    return SccPartition(count=cid, comp_id=tuple(comp))
