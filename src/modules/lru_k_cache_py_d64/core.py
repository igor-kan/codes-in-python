from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

from collections import deque


class LRUKCache:
    def __init__(self, capacity: int, k: int = 2) -> None:
        if capacity <= 0:
            raise ValidationError("capacity must be positive")
        if k <= 0:
            raise ValidationError("k must be positive")
        self.capacity = capacity
        self.k = k
        self._values: Dict[int, int] = {}
        self._hist: Dict[int, deque] = {}
        self._clock = 0

    def __len__(self) -> int:
        return len(self._values)

    def _touch(self, key: int) -> None:
        self._clock += 1
        hist = self._hist.get(key)
        if hist is None:
            hist = deque(maxlen=self.k)
            self._hist[key] = hist
        hist.append(self._clock)

    def _score(self, key: int) -> Tuple[int, int]:
        hist = self._hist[key]
        kth = hist[0] if len(hist) >= self.k else 0
        return (kth, hist[-1])

    def _evict(self) -> None:
        victim = min(self._values, key=self._score)
        del self._values[victim]
        self._hist.pop(victim, None)

    def get(self, key: int) -> Optional[int]:
        if key not in self._values:
            return None
        self._touch(key)
        return self._values[key]

    def put(self, key: int, value: int) -> None:
        if key in self._values:
            self._values[key] = value
            self._touch(key)
            return
        while len(self._values) >= self.capacity:
            self._evict()
        self._values[key] = value
        self._touch(key)

    def keys(self) -> List[int]:
        return list(self._values.keys())

    def stats(self) -> LRUKStats:
        return LRUKStats(capacity=self.capacity, size=len(self._values))
