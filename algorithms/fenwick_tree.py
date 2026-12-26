"""Fenwick Tree (Binary Indexed Tree) for dynamic prefix and range sums.

Supports point updates and prefix/range sum queries in logarithmic time.

Time complexity: O(log n) per update/query, O(n) build.
Space complexity: O(n)
"""

from __future__ import annotations

from typing import List, Sequence


class FenwickTree:
    """0-indexed API backed by a 1-indexed Binary Indexed Tree."""

    def __init__(self, values: Sequence[float]) -> None:
        self.n = len(values)
        self.tree: List[float] = [0.0] * (self.n + 1)
        for i, v in enumerate(values, start=1):
            self.tree[i] += v
            parent = i + (i & -i)
            if parent <= self.n:
                self.tree[parent] += self.tree[i]

    def add(self, index: int, delta: float) -> None:
        """Add ``delta`` to element at 0-based ``index``."""
        if not (0 <= index < self.n):
            raise IndexError("Index out of bounds")
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def prefix_sum(self, index: int) -> float:
        """Return sum of elements in ``[0, index]`` inclusive."""
        if index < 0:
            return 0.0
        if index >= self.n:
            index = self.n - 1
        i = index + 1
        total = 0.0
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def range_sum(self, left: int, right: int) -> float:
        """Return sum of elements in ``[left, right]`` inclusive."""
        if left > right:
            return 0.0
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


if __name__ == "__main__":
    data = [1.0, 3.0, 5.0, 7.0, 9.0, 11.0]
    bit = FenwickTree(data)
    assert bit.range_sum(0, 5) == 36.0
    assert bit.range_sum(1, 3) == 15.0
    bit.add(2, 5.0)
    assert bit.range_sum(1, 3) == 20.0
    assert bit.prefix_sum(5) == 41.0
    assert bit.range_sum(4, 2) == 0.0
