"""Matrix exponential ``exp(A)`` via scaling-and-squaring Taylor series.

Scales ``A`` by ``2^-s`` so that ``||A||_inf / 2^s <= 0.5``, evaluates the
convergent power series for ``exp(A / 2^s)``, and squares ``s`` times.
"""

from __future__ import annotations

import math
from typing import List, Sequence

Matrix = List[List[float]]


def _matmul(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    out = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = a[i][k]
            if aik == 0.0:
                continue
            for j in range(n):
                out[i][j] += aik * b[k][j]
    return out


def _inf_norm(a: Matrix) -> float:
    return max((sum(abs(v) for v in row) for row in a), default=0.0)


def matrix_exp(a: Sequence[Sequence[float]], tol: float = 1e-14, max_terms: int = 100) -> Matrix:
    """Compute the matrix exponential ``exp(A)`` for a square matrix ``A``."""
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("Matrix must be square")

    mat: Matrix = [list(row) for row in a]
    norm = _inf_norm(mat)
    squarings = max(0, math.ceil(math.log2(norm / 0.5))) if norm > 0.5 else 0
    scale = 2.0**squarings
    scaled = [[v / scale for v in row] for row in mat]

    result: Matrix = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    term: Matrix = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

    for k in range(1, max_terms + 1):
        term = _matmul(term, scaled)
        inv_k = 1.0 / k
        for i in range(n):
            for j in range(n):
                term[i][j] *= inv_k
                result[i][j] += term[i][j]
        if _inf_norm(term) < tol:
            break

    for _ in range(squarings):
        result = _matmul(result, result)
    return result


if __name__ == "__main__":
    # Skew-symmetric rotation generator: exp([[0, -theta], [theta, 0]]) = rotation(theta)
    theta = math.pi / 3.0
    rot = matrix_exp([[0.0, -theta], [theta, 0.0]])
    assert abs(rot[0][0] - math.cos(theta)) < 1e-12
    assert abs(rot[0][1] + math.sin(theta)) < 1e-12
    assert abs(rot[1][0] - math.sin(theta)) < 1e-12
    assert abs(rot[1][1] - math.cos(theta)) < 1e-12

    # Diagonal matrix exponential
    d_exp = matrix_exp([[1.0, 0.0], [0.0, -2.0]])
    assert abs(d_exp[0][0] - math.e) < 1e-12
    assert abs(d_exp[1][1] - math.exp(-2.0)) < 1e-12
