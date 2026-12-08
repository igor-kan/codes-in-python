from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

import random


def _contract_trial(n: int, edges: List[Tuple[int, int]], rng: random.Random) -> int:
    weight = [[0] * n for _ in range(n)]
    for u, v in edges:
        if u != v:
            weight[u][v] += 1
            weight[v][u] += 1
    alive = [True] * n
    remaining = n
    while remaining > 2:
        verts = [i for i in range(n) if alive[i]]
        total = 0
        for x in range(len(verts)):
            a = verts[x]
            for y in range(x + 1, len(verts)):
                total += weight[a][verts[y]]
        if total == 0:
            a, b = verts[0], verts[1]
        else:
            pick = rng.randrange(total)
            acc = 0
            a = b = -1
            for x in range(len(verts)):
                va = verts[x]
                for y in range(x + 1, len(verts)):
                    vb = verts[y]
                    acc += weight[va][vb]
                    if pick < acc:
                        a, b = va, vb
                        break
                if a != -1:
                    break
        for k in range(n):
            if k != a and k != b:
                weight[a][k] += weight[b][k]
                weight[k][a] = weight[a][k]
        weight[a][a] = 0
        for k in range(n):
            weight[b][k] = 0
            weight[k][b] = 0
        alive[b] = False
        remaining -= 1
    verts = [i for i in range(n) if alive[i]]
    if len(verts) < 2:
        return 0
    return weight[verts[0]][verts[1]]


def karger_min_cut(
    n: int, edges: List[Tuple[int, int]], trials: int = 100, seed: int = 0
) -> KargerResult:
    if n <= 0:
        raise ValidationError("n must be positive")
    if trials <= 0:
        raise ValidationError("trials must be positive")
    if n == 1:
        return KargerResult(cut=0, trials=trials)
    rng = random.Random(seed)
    best = None
    for _ in range(trials):
        cut = _contract_trial(n, edges, rng)
        if best is None or cut < best:
            best = cut
    return KargerResult(cut=0 if best is None else best, trials=trials)


def brute_force_min_cut(n: int, edges: List[Tuple[int, int]]) -> int:
    if n <= 1:
        return 0
    best = None
    limit = 1 << n
    for mask in range(1, limit - 1):
        cut = 0
        for u, v in edges:
            if ((mask >> u) & 1) != ((mask >> v) & 1):
                cut += 1
        if best is None or cut < best:
            best = cut
    return 0 if best is None else best
