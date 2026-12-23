from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _saddle_require_matrix(matrix: List[List[int]]) -> List[List[int]]:
    if not isinstance(matrix, (list, tuple)) or not matrix:
        raise ValidationError("matrix must be a non-empty sequence of rows")
    rows: List[List[int]] = []
    width: Optional[int] = None
    for row in matrix:
        if not isinstance(row, (list, tuple)) or not row:
            raise ValidationError("matrix rows must be non-empty sequences")
        if width is None:
            width = len(row)
        elif len(row) != width:
            raise ValidationError("matrix rows must share the same width")
        converted: List[int] = []
        for item in row:
            if isinstance(item, bool) or not isinstance(item, int):
                raise ValidationError("matrix entries must be integers")
            converted.append(item)
        rows.append(converted)
    return rows


def saddleback_search(matrix: List[List[int]], target: int) -> SaddlebackResult:
    rows = _saddle_require_matrix(matrix)
    if isinstance(target, bool) or not isinstance(target, int):
        raise ValidationError("target must be an integer")
    row_index = 0
    col_index = len(rows[0]) - 1
    probes = 0
    while row_index < len(rows) and col_index >= 0:
        probes += 1
        current = rows[row_index][col_index]
        if current == target:
            return SaddlebackResult(found=True, row=row_index, col=col_index, probes=probes)
        if current > target:
            col_index -= 1
        else:
            row_index += 1
    return SaddlebackResult(found=False, row=-1, col=-1, probes=probes)
