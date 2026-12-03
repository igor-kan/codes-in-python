from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class _TSTNode:
    __slots__ = ("char", "left", "mid", "right", "terminal")

    def __init__(self, char: str) -> None:
        self.char = char
        self.left: Optional["_TSTNode"] = None
        self.mid: Optional["_TSTNode"] = None
        self.right: Optional["_TSTNode"] = None
        self.terminal = False


class TernarySearchTree:
    def __init__(self) -> None:
        self.root: Optional[_TSTNode] = None
        self._words = 0
        self._nodes = 0

    def __len__(self) -> int:
        return self._words

    def insert(self, word: str) -> bool:
        if word == "":
            raise ValidationError("word must be non-empty")
        if self.root is None:
            self.root = _TSTNode(word[0])
            self._nodes += 1
        node = self.root
        index = 0
        while True:
            char = word[index]
            if char < node.char:
                if node.left is None:
                    node.left = _TSTNode(char)
                    self._nodes += 1
                node = node.left
            elif char > node.char:
                if node.right is None:
                    node.right = _TSTNode(char)
                    self._nodes += 1
                node = node.right
            else:
                index += 1
                if index == len(word):
                    if node.terminal:
                        return False
                    node.terminal = True
                    self._words += 1
                    return True
                if node.mid is None:
                    node.mid = _TSTNode(word[index])
                    self._nodes += 1
                node = node.mid

    def contains(self, word: str) -> bool:
        if word == "":
            return False
        node = self.root
        index = 0
        while node is not None:
            char = word[index]
            if char < node.char:
                node = node.left
            elif char > node.char:
                node = node.right
            else:
                index += 1
                if index == len(word):
                    return node.terminal
                node = node.mid
        return False

    def _walk(self, node: Optional[_TSTNode], prefix: str, out: List[str]) -> None:
        if node is None:
            return
        self._walk(node.left, prefix, out)
        current = prefix + node.char
        if node.terminal:
            out.append(current)
        self._walk(node.mid, current, out)
        self._walk(node.right, prefix, out)

    def keys(self, prefix: str = "") -> List[str]:
        out: List[str] = []
        if prefix == "":
            self._walk(self.root, "", out)
            return out
        node = self.root
        index = 0
        while node is not None:
            char = prefix[index]
            if char < node.char:
                node = node.left
            elif char > node.char:
                node = node.right
            else:
                index += 1
                if index == len(prefix):
                    if node.terminal:
                        out.append(prefix)
                    self._walk(node.mid, prefix, out)
                    return out
                node = node.mid
        return out

    def stats(self) -> TSTStats:
        return TSTStats(words=self._words, nodes=self._nodes)
