from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _d2(a: Tuple[float, ...], b: Tuple[float, ...]) -> float:
    return sum((x - y) * (x - y) for x, y in zip(a, b))


def kmeans_lloyd(points: List[Tuple[float, ...]], k: int, max_iter: int = 40) -> ClusterModel:
    if not points or k <= 0 or k > len(points):
        raise ValidationError("invalid k for kmeans")
    dim = len(points[0])
    centroids = [points[i] for i in range(k)]
    labels = [0] * len(points)
    inertia = 0.0
    for _ in range(max_iter):
        changed = False
        inertia = 0.0
        for idx, pt in enumerate(points):
            best_c = min(range(k), key=lambda c: _d2(pt, centroids[c]))
            inertia += _d2(pt, centroids[best_c])
            if best_c != labels[idx]:
                labels[idx] = best_c
                changed = True
        new_c = []
        for c in range(k):
            members = [points[i] for i, lb in enumerate(labels) if lb == c]
            if not members:
                new_c.append(centroids[c])
            else:
                new_c.append(tuple(sum(m[d] for m in members) / len(members) for d in range(dim)))
        centroids = new_c
        if not changed:
            break
    return ClusterModel(labels=tuple(labels), centroids=tuple(centroids), inertia=inertia)
