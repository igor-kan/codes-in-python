from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class _Leaf:
    __slots__ = ("key",)

    def __init__(self, key: bytes) -> None:
        self.key = key


class _Branch:
    __slots__ = ("byte", "bit", "left", "right")

    def __init__(self, byte: int, bit: int, left, right) -> None:
        self.byte = byte
        self.bit = bit
        self.left = left
        self.right = right


class CritBitTree:
    def __init__(self) -> None:
        self._root = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __contains__(self, key) -> bool:
        return self.contains(key)

    @staticmethod
    def _raw(key) -> bytes:
        if not isinstance(key, (bytes, bytearray)):
            raise ValidationError("crit-bit keys must be bytes")
        data = bytes(key)
        if b"\x00" in data:
            raise ValidationError("crit-bit keys must not contain NUL bytes")
        return data + b"\x00"

    @staticmethod
    def _bit(raw: bytes, byte: int, bit: int) -> int:
        if byte >= len(raw):
            return 0
        return (raw[byte] >> (7 - bit)) & 1

    @staticmethod
    def _crit(a: bytes, b: bytes) -> Tuple[int, int]:
        limit = min(len(a), len(b))
        idx = 0
        while idx < limit and a[idx] == b[idx]:
            idx += 1
        diff = a[idx] ^ b[idx]
        bit = 0
        while (diff & (0x80 >> bit)) == 0:
            bit += 1
        return idx, bit

    def insert(self, key) -> bool:
        raw = self._raw(key)
        if self._root is None:
            self._root = _Leaf(raw)
            self._size = 1
            return True
        node = self._root
        while isinstance(node, _Branch):
            node = node.right if self._bit(raw, node.byte, node.bit) else node.left
        if node.key == raw:
            return False
        byte, bit = self._crit(raw, node.key)
        parent = None
        cur = self._root
        while isinstance(cur, _Branch) and (cur.byte, cur.bit) < (byte, bit):
            parent = cur
            cur = cur.right if self._bit(raw, cur.byte, cur.bit) else cur.left
        branch = _Branch(byte, bit, None, None)
        if self._bit(raw, byte, bit):
            branch.left = cur
            branch.right = _Leaf(raw)
        else:
            branch.left = _Leaf(raw)
            branch.right = cur
        if parent is None:
            self._root = branch
        elif self._bit(raw, parent.byte, parent.bit):
            parent.right = branch
        else:
            parent.left = branch
        self._size += 1
        return True

    def contains(self, key) -> bool:
        raw = self._raw(key)
        node = self._root
        while isinstance(node, _Branch):
            node = node.right if self._bit(raw, node.byte, node.bit) else node.left
        return isinstance(node, _Leaf) and node.key == raw

    def discard(self, key) -> bool:
        raw = self._raw(key)
        parent = None
        cur = self._root
        while isinstance(cur, _Branch):
            parent = cur
            cur = cur.right if self._bit(raw, cur.byte, cur.bit) else cur.left
        if not isinstance(cur, _Leaf) or cur.key != raw:
            return False
        if parent is None:
            self._root = None
        else:
            grand = None
            node = self._root
            while node is not parent:
                grand = node
                node = node.right if self._bit(raw, node.byte, node.bit) else node.left
            sibling = parent.left if parent.right is cur else parent.right
            if grand is None:
                self._root = sibling
            elif grand.right is parent:
                grand.right = sibling
            else:
                grand.left = sibling
        self._size -= 1
        return True

    def keys(self) -> List[bytes]:
        out: List[bytes] = []
        stack: List[_Branch] = []
        node = self._root
        while stack or node is not None:
            while isinstance(node, _Branch):
                stack.append(node)
                node = node.left
            if isinstance(node, _Leaf):
                out.append(node.key[:-1])
            node = None
            if stack:
                node = stack.pop().right
        return out

    def stats(self) -> CritBitStats:
        nodes = 0
        depth = 0
        stack = [(self._root, 0)] if self._root is not None else []
        while stack:
            node, level = stack.pop()
            nodes += 1
            if level > depth:
                depth = level
            if isinstance(node, _Branch):
                stack.append((node.left, level + 1))
                stack.append((node.right, level + 1))
        return CritBitStats(keys=self._size, nodes=nodes, depth=depth)
