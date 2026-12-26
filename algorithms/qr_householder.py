"""QR decomposition using Householder reflections.

Factorizes an ``m x n`` matrix (``m >= n``) into an orthogonal matrix ``Q``
and an upper triangular matrix ``R`` with superior numerical stability.

Time complexity: O(m * n^2)
"""

from __future__ import annotations

import math
from typing import List, Sequence, Tuple

Matrix = List[List[float]]


def qr_householder(a: Sequence[Sequence[float]]) -> Tuple[Matrix, Matrix]:
    """Compute ``A = Q @ R`` using Householder reflectors."""
    m = len(a)
    n = len(a[0]) if m else 0
    if m < n:
        raise ValueError("Expected m >= n")

    r: Matrix = [list(row) for row in a]
    q: Matrix = [[1.0 if i == j else 0.0 for j in range(m)] for i in range(m)]

    for k in range(n):
        norm_x = math.sqrt(sum(r[i][k] ** 2 for i in range(k, m)))
        if norm_x == 0.0:
            continue
        sign = 1.0 if r[k][k] >= 0.0 else -1.0
        u0 = r[k][k] + sign * norm_x
        v = [0.0] * (m - k)
        v[0] = 1.0
        for i in range(1, m - k):
            v[i] = r[k + i][k] / u0
        beta = 2.0 / sum(vi * vi for vi in v)

        # Apply reflector from the left to R
        for j in range(k, n):
            dot = sum(v[i] * r[k + i][j] for i in range(m - k))
            for i in range(m - k):
                r[k + i][j] -= beta * dot * v[i]

        # Accumulate Q = Q @ H_k
        for i in range(m):
            dot = sum(q[i][k + j] * v[j] for j in range(m - k))
            for j in range(m - k):
                q[i][k + j] -= beta * dot * v[j]

    return q, r


if __name__ == "__main__":
    a = [[12.0, -51.0, 4.0], [6.0, 167.0, -68.0], [-4.0, 24.0, -41.0]]
    q, r = qr_householder(a)

    # Check Q^T Q == I
    for i in range(3):
        for j in range(3):
            dot = sum(q[k][i] * q[k][j] for k in range(3))
            assert abs(dot - (1.0 if i == j else 0.0)) < 1e-11

    # Check R is upper triangular
    for i in range(3):
        for j in range(i):
            assert abs(r[i][j]) < 1e-11

    # Check Q @ R == A
    for i in range(3):
        for j in range(3):
            val = sum(q[i][k] * r[k][j] for k in range(3))
            assert abs(val - a[i][j]) < 1e-10
