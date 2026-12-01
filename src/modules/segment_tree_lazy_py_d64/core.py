from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class LazySegmentTree:
    def __init__(self, values: List[int]) -> None:
        n = len(values)
        self.n = n
        size = 1
        while size < max(1, n):
            size <<= 1
        self.size = size
        self.tree = [0] * (2 * size)
        self.lazy = [0] * (2 * size)
        for i, value in enumerate(values):
            self.tree[size + i] = value
        for i in range(size - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def _apply(self, node: int, length: int, delta: int) -> None:
        self.tree[node] += delta * length
        self.lazy[node] += delta

    def _push(self, node: int, length: int) -> None:
        if length > 1 and self.lazy[node] != 0:
            half = length // 2
            delta = self.lazy[node]
            self._apply(2 * node, half, delta)
            self._apply(2 * node + 1, half, delta)
            self.lazy[node] = 0

    def _update(self, node: int, left: int, right: int, ql: int, qr: int, delta: int) -> None:
        if qr <= left or right <= ql:
            return
        if ql <= left and right <= qr:
            self._apply(node, right - left, delta)
            return
        self._push(node, right - left)
        mid = (left + right) // 2
        self._update(2 * node, left, mid, ql, qr, delta)
        self._update(2 * node + 1, mid, right, ql, qr, delta)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def _query(self, node: int, left: int, right: int, ql: int, qr: int) -> int:
        if qr <= left or right <= ql:
            return 0
        if ql <= left and right <= qr:
            return self.tree[node]
        self._push(node, right - left)
        mid = (left + right) // 2
        return self._query(2 * node, left, mid, ql, qr) + self._query(2 * node + 1, mid, right, ql, qr)

    def range_add(self, lo: int, hi: int, delta: int) -> None:
        if lo < 0 or hi > self.n or lo >= hi:
            raise ValidationError("invalid range")
        self._update(1, 0, self.size, lo, hi, delta)

    def range_sum(self, lo: int, hi: int) -> int:
        if lo < 0 or hi > self.n or lo > hi:
            raise ValidationError("invalid range")
        return self._query(1, 0, self.size, lo, hi)

    def stats(self) -> SegmentStats:
        return SegmentStats(n=self.n, size=self.size)
