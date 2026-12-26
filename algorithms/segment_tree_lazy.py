"""Segment tree with lazy propagation for range add and range sum queries.

Time complexity: O(log n) per range update and range query.
Space complexity: O(n)
"""

from __future__ import annotations

from typing import List, Sequence


class LazySegmentTree:
    """Range-add, range-sum segment tree using lazy propagation."""

    def __init__(self, values: Sequence[float]) -> None:
        self.n = len(values)
        self.tree: List[float] = [0.0] * (4 * max(1, self.n))
        self.lazy: List[float] = [0.0] * (4 * max(1, self.n))
        if self.n > 0:
            self._build(values, 1, 0, self.n - 1)

    def _build(self, values: Sequence[float], node: int, start: int, end: int) -> None:
        if start == end:
            self.tree[node] = values[start]
            return
        mid = (start + end) // 2
        self._build(values, 2 * node, start, mid)
        self._build(values, 2 * node + 1, mid + 1, end)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def _push(self, node: int, start: int, end: int) -> None:
        pending = self.lazy[node]
        if pending != 0.0 and start != end:
            mid = (start + end) // 2
            left, right = 2 * node, 2 * node + 1
            self.tree[left] += pending * (mid - start + 1)
            self.tree[right] += pending * (end - mid)
            self.lazy[left] += pending
            self.lazy[right] += pending
            self.lazy[node] = 0.0

    def range_add(self, left: int, right: int, delta: float) -> None:
        """Add ``delta`` to every element in ``[left, right]`` inclusive."""
        self._update(1, 0, self.n - 1, left, right, delta)

    def _update(self, node: int, start: int, end: int, l: int, r: int, delta: float) -> None:
        if r < start or end < l:
            return
        if l <= start and end <= r:
            self.tree[node] += delta * (end - start + 1)
            self.lazy[node] += delta
            return
        self._push(node, start, end)
        mid = (start + end) // 2
        self._update(2 * node, start, mid, l, r, delta)
        self._update(2 * node + 1, mid + 1, end, l, r, delta)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def range_sum(self, left: int, right: int) -> float:
        """Return sum of elements in ``[left, right]`` inclusive."""
        return self._query(1, 0, self.n - 1, left, right)

    def _query(self, node: int, start: int, end: int, l: int, r: int) -> float:
        if r < start or end < l:
            return 0.0
        if l <= start and end <= r:
            return self.tree[node]
        self._push(node, start, end)
        mid = (start + end) // 2
        return self._query(2 * node, start, mid, l, r) + self._query(
            2 * node + 1, mid + 1, end, l, r
        )


if __name__ == "__main__":
    arr = [1.0, 2.0, 3.0, 4.0, 5.0]
    st = LazySegmentTree(arr)
    assert st.range_sum(0, 4) == 15.0
    st.range_add(1, 3, 10.0)
    assert st.range_sum(0, 4) == 45.0
    assert st.range_sum(2, 2) == 13.0
    st.range_add(0, 2, -2.0)
    assert st.range_sum(0, 1) == 9.0
