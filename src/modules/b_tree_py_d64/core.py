from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class BTreeNode:
    __slots__ = ("leaf", "keys", "children")

    def __init__(self, leaf: bool) -> None:
        self.leaf = leaf
        self.keys: List[int] = []
        self.children: List["BTreeNode"] = []


class BTree:
    def __init__(self, t: int = 2) -> None:
        if t < 2:
            raise ValidationError("minimum degree must be at least two")
        self.t = t
        self.root = BTreeNode(True)
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def search(self, key: int) -> bool:
        node = self.root
        while True:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            if i < len(node.keys) and node.keys[i] == key:
                return True
            if node.leaf:
                return False
            node = node.children[i]

    def insert(self, key: int) -> bool:
        if self.search(key):
            return False
        if len(self.root.keys) == 2 * self.t - 1:
            fresh = BTreeNode(False)
            fresh.children.append(self.root)
            self._split_child(fresh, 0)
            self.root = fresh
        self._insert_nonfull(self.root, key)
        self._size += 1
        return True

    def _split_child(self, parent: BTreeNode, idx: int) -> None:
        t = self.t
        child = parent.children[idx]
        sibling = BTreeNode(child.leaf)
        mid = child.keys[t - 1]
        sibling.keys = child.keys[t:]
        child.keys = child.keys[: t - 1]
        if not child.leaf:
            sibling.children = child.children[t:]
            child.children = child.children[:t]
        parent.keys.insert(idx, mid)
        parent.children.insert(idx + 1, sibling)

    def _insert_nonfull(self, node: BTreeNode, key: int) -> None:
        i = len(node.keys) - 1
        if node.leaf:
            node.keys.append(0)
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
            return
        while i >= 0 and key < node.keys[i]:
            i -= 1
        i += 1
        if len(node.children[i].keys) == 2 * self.t - 1:
            self._split_child(node, i)
            if key > node.keys[i]:
                i += 1
        self._insert_nonfull(node.children[i], key)

    def to_list(self) -> List[int]:
        out: List[int] = []
        self._walk(self.root, out)
        return out

    def _walk(self, node: BTreeNode, out: List[int]) -> None:
        for i, key in enumerate(node.keys):
            if not node.leaf:
                self._walk(node.children[i], out)
            out.append(key)
        if not node.leaf:
            self._walk(node.children[len(node.keys)], out)

    def height(self) -> int:
        h = 1
        node = self.root
        while not node.leaf:
            h += 1
            node = node.children[0]
        return h

    def stats(self) -> BTreeStats:
        return BTreeStats(size=self._size, height=self.height())
