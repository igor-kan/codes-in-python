from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def shoelace_area(points: List[Tuple[int, int]]) -> PolygonArea:
    if len(points) < 3:
        raise ValidationError("polygon needs at least three vertices")
    total = 0
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        total += x1 * y2 - x2 * y1
    if total > 0:
        orientation = 1
    elif total < 0:
        orientation = -1
    else:
        orientation = 0
    return PolygonArea(area2=abs(total), orientation=orientation)
