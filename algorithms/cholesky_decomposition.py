"""Cholesky decomposition (A = L L^T) for symmetric positive-definite matrices.

Computes the lower triangular Cholesky factor and provides forward/backward
substitution to solve SPD linear systems efficiently.

Time complexity: O(n^3 / 3)
"""

from __future__ import annotations

import math
from typing import List, Sequence

Matrix = List[List[float]]


def cholesky(a: Sequence[Sequence[float]]) -> Matrix:
    """Compute lower-triangular ``L`` such that ``A = L @ L.T``."""
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("Matrix must be square")

    l_mat: Matrix = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = sum(l_mat[i][k] * l_mat[j][k] for k in range(j))
            if i == j:
                val = a[i][i] - s
                if val <= 0.0:
                    raise ValueError("Matrix is not positive definite")
                l_mat[i][j] = math.sqrt(val)
            else:
                l_mat[i][j] = (a[i][j] - s) / l_mat[j][j]
    return l_mat


def cholesky_solve(l_mat: Matrix, b: Sequence[float]) -> List[float]:
    """Solve ``L L^T x = b`` using forward and backward substitution."""
    n = len(b)
    y = [0.0] * n
    for i in range(n):
        y[i] = (b[i] - sum(l_mat[i][k] * y[k] for k in range(i))) / l_mat[i][i]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(l_mat[k][i] * x[k] for k in range(i + 1, n))) / l_mat[i][i]
    return x


if __name__ == "__main__":
    a = [[4.0, 12.0, -16.0], [12.0, 37.0, -43.0], [-16.0, -43.0, 98.0]]
    l_mat = cholesky(a)
    expected = [[2.0, 0.0, 0.0], [6.0, 1.0, 0.0], [-8.0, 5.0, 3.0]]
    for i in range(3):
        for j in range(3):
            assert abs(l_mat[i][j] - expected[i][j]) < 1e-12

    b = [1.0, 2.0, 3.0]
    x = cholesky_solve(l_mat, b)
    for i in range(3):
        assert abs(sum(a[i][j] * x[j] for j in range(3)) - b[i]) < 1e-10
