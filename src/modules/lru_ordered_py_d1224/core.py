from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

from collections import OrderedDict

class LruCachePy:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValidationError("capacity must be positive")
        self.capacity = capacity
        self._d: OrderedDict[str, int] = OrderedDict()
        self.hits = 0
        self.misses = 0

    def get(self, key: str) -> Optional[int]:
        if key not in self._d:
            self.misses += 1
            return None
        self.hits += 1
        self._d.move_to_end(key)
        return self._d[key]

    def put(self, key: str, value: int) -> None:
        if key in self._d:
            self._d.move_to_end(key)
            self._d[key] = value
            return
        if len(self._d) >= self.capacity:
            self._d.popitem(last=False)
        self._d[key] = value
