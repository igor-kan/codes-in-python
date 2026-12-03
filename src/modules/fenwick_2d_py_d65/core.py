from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class Fenwick2D:
    def __init__(self, rows: int, cols: int) -> None:
        if rows <= 0 or cols <= 0:
            raise ValidationError("dimensions must be positive")
        self.rows = rows
        self.cols = cols
        self.tree: List[List[int]] = [[0] * (cols + 1) for _ in range(rows + 1)]

    def _add(self, row: int, col: int, delta: int) -> None:
        i = row + 1
        while i <= self.rows:
            line = self.tree[i]
            j = col + 1
            while j <= self.cols:
                line[j] += delta
                j += j & -j
            i += i & -i

    def update(self, row: int, col: int, delta: int) -> None:
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            raise ValidationError("index out of range")
        self._add(row, col, delta)

    def _prefix(self, row: int, col: int) -> int:
        total = 0
        i = row
        while i > 0:
            line = self.tree[i]
            j = col
            while j > 0:
                total += line[j]
                j -= j & -j
            i -= i & -i
        return total

    def rect(self, r1: int, c1: int, r2: int, c2: int) -> int:
        if not (0 <= r1 <= r2 <= self.rows and 0 <= c1 <= c2 <= self.cols):
            raise ValidationError("invalid rectangle")
        return (
            self._prefix(r2, c2)
            - self._prefix(r1, c2)
            - self._prefix(r2, c1)
            + self._prefix(r1, c1)
        )

    def point(self, row: int, col: int) -> int:
        return self.rect(row, col, row + 1, col + 1)

    def set(self, row: int, col: int, value: int) -> None:
        current = self.point(row, col)
        self.update(row, col, value - current)

    def stats(self) -> Fenwick2DStats:
        return Fenwick2DStats(rows=self.rows, cols=self.cols)
