from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

from collections import OrderedDict


class SegmentedLruCache:
    def __init__(self, capacity: int, protected_ratio: float = 0.8) -> None:
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
            raise ValidationError("capacity must be a positive integer")
        ratio = float(protected_ratio)
        if not math.isfinite(ratio) or ratio <= 0.0 or ratio >= 1.0:
            raise ValidationError("protected_ratio must lie strictly between zero and one")
        self.capacity = capacity
        if capacity == 1:
            protected_cap = 0
        else:
            protected_cap = int(math.ceil(capacity * ratio))
            if protected_cap < 1:
                protected_cap = 1
            if protected_cap > capacity - 1:
                protected_cap = capacity - 1
        self.protected_cap = protected_cap
        self.probation_cap = capacity - protected_cap
        self._probation = OrderedDict()
        self._protected = OrderedDict()
        self.hits = 0
        self.misses = 0

    def __len__(self) -> int:
        return len(self._probation) + len(self._protected)

    def __contains__(self, key) -> bool:
        return key in self._protected or key in self._probation

    def get(self, key, default=None):
        protected = self._protected
        probation = self._probation
        if key in protected:
            protected.move_to_end(key)
            self.hits += 1
            return protected[key]
        if key in probation:
            value = probation.pop(key)
            protected[key] = value
            self.hits += 1
            self._rebalance()
            return value
        self.misses += 1
        return default

    def put(self, key, value) -> None:
        if key in self._protected:
            self._protected[key] = value
            self._protected.move_to_end(key)
            return
        if key in self._probation:
            self._probation[key] = value
            self._probation.move_to_end(key)
            return
        self._probation[key] = value
        self._rebalance()

    def _rebalance(self) -> None:
        while len(self._protected) > self.protected_cap:
            key, value = self._protected.popitem(last=False)
            self._probation[key] = value
        while len(self._probation) > self.probation_cap:
            self._probation.popitem(last=False)

    def stats(self) -> SlruStats:
        return SlruStats(
            capacity=self.capacity,
            probation=len(self._probation),
            protected=len(self._protected),
            hits=self.hits,
            misses=self.misses,
        )
