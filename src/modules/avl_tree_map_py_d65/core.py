from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class _AVLNode:
    __slots__ = ("key", "value", "left", "right", "height")

    def __init__(self, key: int, value: int) -> None:
        self.key = key
        self.value = value
        self.left: Optional["_AVLNode"] = None
        self.right: Optional["_AVLNode"] = None
        self.height = 1


class AVLMap:
    def __init__(self) -> None:
        self.root: Optional[_AVLNode] = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    @staticmethod
    def _height(node: Optional[_AVLNode]) -> int:
        return 0 if node is None else node.height

    def _fix(self, node: _AVLNode) -> _AVLNode:
        node.height = 1 + max(self._height(node.left), self._height(node.right))
        return node

    def _balance(self, node: _AVLNode) -> int:
        return self._height(node.left) - self._height(node.right)

    def _rotate_right(self, root: _AVLNode) -> _AVLNode:
        pivot = root.left
        root.left = pivot.right
        pivot.right = root
        self._fix(root)
        return self._fix(pivot)

    def _rotate_left(self, root: _AVLNode) -> _AVLNode:
        pivot = root.right
        root.right = pivot.left
        pivot.left = root
        self._fix(root)
        return self._fix(pivot)

    def _rebalance(self, node: _AVLNode) -> _AVLNode:
        self._fix(node)
        factor = self._balance(node)
        if factor > 1:
            if self._balance(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if factor < -1:
            if self._balance(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    def _find(self, key: int) -> Optional[_AVLNode]:
        node = self.root
        while node is not None:
            if key == node.key:
                return node
            node = node.left if key < node.key else node.right
        return None

    def get(self, key: int) -> Optional[int]:
        node = self._find(key)
        return None if node is None else node.value

    def contains(self, key: int) -> bool:
        return self._find(key) is not None

    def put(self, key: int, value: int) -> bool:
        def insert(node: Optional[_AVLNode]) -> _AVLNode:
            if node is None:
                return _AVLNode(key, value)
            if key == node.key:
                node.value = value
                return node
            if key < node.key:
                node.left = insert(node.left)
            else:
                node.right = insert(node.right)
            return self._rebalance(node)

        fresh = not self.contains(key)
        self.root = insert(self.root)
        if fresh:
            self._size += 1
        return fresh

    def keys(self) -> List[int]:
        out: List[int] = []
        stack: List[_AVLNode] = []
        node = self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            out.append(node.key)
            node = node.right
        return out

    def stats(self) -> AVLStats:
        return AVLStats(size=self._size, height=self._height(self.root))
