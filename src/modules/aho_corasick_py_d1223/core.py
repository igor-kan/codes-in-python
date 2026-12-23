from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def build_and_count_ac(patterns: List[str], text: str) -> int:
    nodes = [PyAcNode(edges={})]
    for pat in patterns:
        cur = 0
        for ch in pat:
            if ch not in nodes[cur].edges:
                nodes[cur].edges[ch] = len(nodes)
                nodes.append(PyAcNode(edges={}))
            cur = nodes[cur].edges[ch]
        nodes[cur].hits += 1
    q = list(nodes[0].edges.values())
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        nodes[u].hits += nodes[nodes[u].fail].hits
        for ch, v in nodes[u].edges.items():
            f = nodes[u].fail
            while f and ch not in nodes[f].edges:
                f = nodes[f].fail
            nodes[v].fail = nodes[f].edges.get(ch, 0)
            q.append(v)
    cur = 0
    total = 0
    for ch in text:
        while cur and ch not in nodes[cur].edges:
            cur = nodes[cur].fail
        cur = nodes[cur].edges.get(ch, 0)
        total += nodes[cur].hits
    return total
