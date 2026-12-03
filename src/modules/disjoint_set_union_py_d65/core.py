from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class DisjointSet:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValidationError("n must be non-negative")
        self.n = n
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        if not (0 <= x < self.n):
            raise ValidationError("index out of range")
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != x:
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root

    def union(self, a: int, b: int) -> bool:
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return False
        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1
        self.components -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    def groups(self) -> List[List[int]]:
        buckets: Dict[int, List[int]] = {}
        for x in range(self.n):
            buckets.setdefault(self.find(x), []).append(x)
        return [sorted(values) for _, values in sorted(buckets.items())]

    def stats(self) -> UnionFindStats:
        return UnionFindStats(elements=self.n, components=self.components)
