from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _is_left(
    x1: float, y1: float, x2: float, y2: float, px: float, py: float
) -> float:
    return (x2 - x1) * (py - y1) - (px - x1) * (y2 - y1)


def winding_number(
    point: Tuple[float, float], polygon: List[Tuple[float, float]]
) -> WindingResult:
    if len(polygon) < 3:
        raise ValidationError("polygon needs at least three vertices")
    px = float(point[0])
    py = float(point[1])
    n = len(polygon)
    winding = 0
    for i in range(n):
        x1, y1 = polygon[i]
        x2, y2 = polygon[(i + 1) % n]
        if y1 <= py:
            if y2 > py and _is_left(x1, y1, x2, y2, px, py) > 0.0:
                winding += 1
        else:
            if y2 <= py and _is_left(x1, y1, x2, y2, px, py) < 0.0:
                winding -= 1
    return WindingResult(winding=winding, inside=winding != 0)
