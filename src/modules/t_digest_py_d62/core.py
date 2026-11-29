from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

class TDigest:
    def __init__(self, compression: float = 100.0) -> None:
        if not math.isfinite(float(compression)) or float(compression) < 10.0:
            raise ValidationError("compression must be finite and at least 10")
        self.compression = float(compression)
        self._points: List[Tuple[float, float]] = []
        self._centroids: List[List[float]] = []
        self._total = 0.0
        self._min = math.inf
        self._max = -math.inf

    @property
    def count(self) -> float:
        return self._total

    def add(self, value: float, weight: float = 1.0) -> None:
        x = float(value)
        w = float(weight)
        if not math.isfinite(x) or not math.isfinite(w) or w <= 0.0:
            raise ValidationError("values and weights must be finite, weights positive")
        self._points.append((x, w))
        self._total += w
        if x < self._min:
            self._min = x
        if x > self._max:
            self._max = x
        if len(self._points) >= 128:
            self._flush()

    def _flush(self) -> None:
        if not self._points:
            return
        pooled = list(self._points)
        pooled.extend((mean, weight) for mean, weight in self._centroids)
        self._points = []
        pooled.sort(key=lambda item: item[0])
        total = sum(weight for _, weight in pooled)
        limit = max(total / self.compression, 1e-12)
        merged: List[List[float]] = []
        cur_mean, cur_weight = pooled[0]
        for x, w in pooled[1:]:
            if cur_weight + w <= limit:
                cur_mean = (cur_mean * cur_weight + x * w) / (cur_weight + w)
                cur_weight += w
            else:
                merged.append([cur_mean, cur_weight])
                cur_mean, cur_weight = x, w
        merged.append([cur_mean, cur_weight])
        self._centroids = merged

    def quantile(self, q: float) -> float:
        probability = float(q)
        if not math.isfinite(probability) or probability < 0.0 or probability > 1.0:
            raise ValidationError("quantile probability must lie in [0, 1]")
        if self._total <= 0.0:
            raise ValidationError("cannot query an empty digest")
        self._flush()
        if probability <= 0.0:
            return self._min
        if probability >= 1.0:
            return self._max
        target = probability * self._total
        cumulative = 0.0
        previous = self._min
        for mean, weight in self._centroids:
            if target <= cumulative + weight:
                fraction = (target - cumulative) / weight
                return previous + (mean - previous) * fraction
            cumulative += weight
            previous = mean
        return self._max

    def merge(self, other: "TDigest") -> "TDigest":
        if not isinstance(other, TDigest):
            raise ValidationError("merge requires another TDigest")
        out = TDigest(max(self.compression, other.compression))
        out._points = list(self._points)
        out._points.extend((mean, weight) for mean, weight in self._centroids)
        out._points.extend(other._points)
        out._points.extend((mean, weight) for mean, weight in other._centroids)
        out._total = self._total + other._total
        out._min = min(self._min, other._min)
        out._max = max(self._max, other._max)
        return out

    def summary(self) -> TDigestSummary:
        self._flush()
        return TDigestSummary(
            count=int(round(self._total)),
            centroids=len(self._centroids),
            minimum=self._min,
            maximum=self._max,
        )
