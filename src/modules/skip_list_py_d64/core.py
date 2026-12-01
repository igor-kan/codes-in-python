from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

import random


class SkipNode:
    __slots__ = ("key", "value", "forward")

    def __init__(self, key: int, value: int, level: int) -> None:
        self.key = key
        self.value = value
        self.forward: List[Optional["SkipNode"]] = [None] * (level + 1)


class SkipList:
    MAX_LEVEL = 8

    def __init__(self, seed: int = 0) -> None:
        self.head = SkipNode(-1, -1, self.MAX_LEVEL)
        self.level = 0
        self.size = 0
        self._rng = random.Random(seed)

    def __len__(self) -> int:
        return self.size

    def _random_level(self) -> int:
        level = 0
        while level < self.MAX_LEVEL and self._rng.random() < 0.5:
            level += 1
        return level

    def get(self, key: int) -> Optional[int]:
        node = self.head
        for i in range(self.level, -1, -1):
            while node.forward[i] is not None and node.forward[i].key < key:
                node = node.forward[i]
        nxt = node.forward[0]
        if nxt is not None and nxt.key == key:
            return nxt.value
        return None

    def put(self, key: int, value: int) -> bool:
        update: List[SkipNode] = [self.head] * (self.MAX_LEVEL + 1)
        node = self.head
        for i in range(self.level, -1, -1):
            while node.forward[i] is not None and node.forward[i].key < key:
                node = node.forward[i]
            update[i] = node
        nxt = node.forward[0]
        if nxt is not None and nxt.key == key:
            nxt.value = value
            return False
        level = self._random_level()
        if level > self.level:
            for i in range(self.level + 1, level + 1):
                update[i] = self.head
            self.level = level
        fresh = SkipNode(key, value, level)
        for i in range(level + 1):
            fresh.forward[i] = update[i].forward[i]
            update[i].forward[i] = fresh
        self.size += 1
        return True

    def remove(self, key: int) -> bool:
        update: List[SkipNode] = [self.head] * (self.MAX_LEVEL + 1)
        node = self.head
        for i in range(self.level, -1, -1):
            while node.forward[i] is not None and node.forward[i].key < key:
                node = node.forward[i]
            update[i] = node
        target = node.forward[0]
        if target is None or target.key != key:
            return False
        for i in range(self.level + 1):
            if update[i].forward[i] is target:
                update[i].forward[i] = target.forward[i]
        while self.level > 0 and self.head.forward[self.level] is None:
            self.level -= 1
        self.size -= 1
        return True

    def items(self) -> List[Tuple[int, int]]:
        out: List[Tuple[int, int]] = []
        node = self.head.forward[0]
        while node is not None:
            out.append((node.key, node.value))
            node = node.forward[0]
        return out

    def stats(self) -> SkipStats:
        return SkipStats(size=self.size, level=self.level)
