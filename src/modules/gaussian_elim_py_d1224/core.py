from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def solve_linear_pp(a: List[List[float]], b: List[float]) -> LinearSolution:
    n = len(b)
    mat = [list(map(float, row)) + [float(b[i])] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(mat[r][col]))
        if abs(mat[piv][col]) < 1e-14:
            raise ValidationError("singular matrix")
        mat[col], mat[piv] = mat[piv], mat[col]
        for r in range(col + 1, n):
            fac = mat[r][col] / mat[col][col]
            for j in range(col, n + 1):
                mat[r][j] -= fac * mat[col][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = mat[i][n] - sum(mat[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s / mat[i][i]
    resid = max(abs(sum(a[i][j] * x[j] for j in range(n)) - b[i]) for i in range(n))
    return LinearSolution(x=tuple(x), max_resid=resid)
