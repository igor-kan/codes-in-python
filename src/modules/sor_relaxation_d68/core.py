from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def sor_solve(
    matrix: List[List[float]],
    rhs: List[float],
    omega: float = 1.0,
    tolerance: float = 1e-10,
    max_iter: int = 1000,
) -> SorResult:
    n = len(matrix)
    if n == 0:
        raise ValidationError("matrix must be non-empty")
    if len(rhs) != n:
        raise ValidationError("rhs length must match matrix size")
    if not (0.0 < omega < 2.0):
        raise ValidationError("relaxation factor must lie in (0, 2)")
    if tolerance <= 0.0 or max_iter <= 0:
        raise ValidationError("tolerance and max_iter must be positive")
    for row in matrix:
        if len(row) != n:
            raise ValidationError("matrix must be square")
    x = [0.0] * n
    residual = 0.0
    for it in range(1, max_iter + 1):
        for i in range(n):
            diag = matrix[i][i]
            if diag == 0.0:
                raise ValidationError("zero pivot on the diagonal")
            row = matrix[i]
            sigma = 0.0
            for j in range(n):
                if j != i:
                    sigma += row[j] * x[j]
            x[i] = (1.0 - omega) * x[i] + omega * (rhs[i] - sigma) / diag
        residual = 0.0
        for i in range(n):
            acc = -rhs[i]
            row = matrix[i]
            for j in range(n):
                acc += row[j] * x[j]
            if abs(acc) > residual:
                residual = abs(acc)
        if residual <= tolerance:
            return SorResult(solution=x, iterations=it, residual=residual)
    return SorResult(solution=x, iterations=max_iter, residual=residual)
