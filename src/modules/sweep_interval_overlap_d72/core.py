from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def max_interval_overlap(intervals: List[Tuple[float, float]]) -> OverlapSummary:
    if not isinstance(intervals, (list, tuple)):
        raise ValidationError("intervals must be a sequence")
    events: List[Tuple[float, int]] = []
    for interval in intervals:
        if not isinstance(interval, (list, tuple)) or len(interval) != 2:
            raise ValidationError("each interval must contain exactly two endpoints")
        start_raw, end_raw = interval
        for endpoint in (start_raw, end_raw):
            if isinstance(endpoint, bool) or not isinstance(endpoint, (int, float)):
                raise ValidationError("interval endpoints must be real numbers")
            if not math.isfinite(float(endpoint)):
                raise ValidationError("interval endpoints must be finite")
        start = float(start_raw)
        end = float(end_raw)
        if start >= end:
            raise ValidationError("interval start must be strictly less than end")
        events.append((start, 1))
        events.append((end, -1))
    if not events:
        return OverlapSummary(max_overlap=0, peak_coordinate=None)
    events.sort(key=lambda item: (item[0], item[1]))
    current = 0
    best = 0
    peak: Optional[float] = None
    for coordinate, delta in events:
        current += delta
        if current > best:
            best = current
            peak = coordinate
    return OverlapSummary(max_overlap=best, peak_coordinate=peak)
