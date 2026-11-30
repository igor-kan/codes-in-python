from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

import bisect


def _calendar_time(value: object) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValidationError("event time must be a nonnegative integer")
    return value


class CalendarQueue:
    def __init__(self, buckets: int = 8) -> None:
        if not isinstance(buckets, int) or isinstance(buckets, bool) or buckets < 1:
            raise ValidationError("bucket count must be a positive integer")
        self._n = max(2, buckets)
        self._width = 1
        self._buckets: List[List[Tuple[int, int, object]]] = [[] for _ in range(self._n)]
        self._size = 0
        self._seq = 0

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return self._size > 0

    def add(self, time: int, item: object) -> None:
        stamp = _calendar_time(time)
        idx = (stamp // self._width) % self._n
        bisect.insort(self._buckets[idx], (stamp, self._seq, item))
        self._seq += 1
        self._size += 1
        if self._size > 2 * self._n:
            self._resize()

    def peek_time(self) -> Optional[int]:
        best: Optional[int] = None
        for bucket in self._buckets:
            if bucket:
                stamp = bucket[0][0]
                if best is None or stamp < best:
                    best = stamp
        return best

    def pop(self) -> Optional[Tuple[int, object]]:
        if self._size == 0:
            return None
        best_idx = -1
        best_key: Optional[Tuple[int, int]] = None
        for idx, bucket in enumerate(self._buckets):
            if not bucket:
                continue
            key = (bucket[0][0], bucket[0][1])
            if best_key is None or key < best_key:
                best_key = key
                best_idx = idx
        stamp, _, item = self._buckets[best_idx].pop(0)
        self._size -= 1
        return stamp, item

    def _all_events(self) -> List[Tuple[int, int, object]]:
        events: List[Tuple[int, int, object]] = []
        for bucket in self._buckets:
            events.extend(bucket)
        events.sort(key=lambda entry: (entry[0], entry[1]))
        return events

    def _resize(self) -> None:
        events = self._all_events()
        if len(events) < 2:
            return
        sample = events[:64]
        span = sample[-1][0] - sample[0][0]
        width = max(1, span // max(1, len(sample) - 1))
        total_span = events[-1][0] - events[0][0]
        buckets = max(2, min(1024, total_span // width + 2))
        self._width = width
        self._n = buckets
        self._buckets = [[] for _ in range(buckets)]
        for stamp, seq, item in events:
            idx = (stamp // width) % buckets
            self._buckets[idx].append((stamp, seq, item))

    def stats(self) -> CalendarStats:
        return CalendarStats(buckets=self._n, width=self._width, size=self._size)
