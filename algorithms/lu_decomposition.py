"""LU decomposition with partial pivoting (PA = LU) and linear solver.

Factorizes a square matrix ``A`` into a permutation matrix ``P``, a unit lower
triangular matrix ``L``, and an upper triangular matrix ``U``.

Time complexity: O(n^3) factorization, O(n^2) per right-hand side solve.
"""

from __future__ import annotations

from typing import List, Sequence, Tuple

Matrix = List[List[float]]


def lu_decompose(a: Sequence[Sequence[float]]) -> Tuple[Matrix, Matrix, List[int]]:
    """Compute PA = LU factorization with partial pivoting.

    Returns:
        ``(L, U, perm)`` where row ``i`` of ``PA`` equals row ``perm[i]`` of ``A``.
    """
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("Matrix must be square")

    u: Matrix = [list(row) for row in a]
    l_mat: Matrix = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    perm = list(range(n))

    for k in range(n):
        pivot = max(range(k, n), key=lambda r: abs(u[r][k]))
        if abs(u[pivot][k]) < 1e-15:
            raise ValueError("Matrix is singular")
        if pivot != k:
            u[k], u[pivot] = u[pivot], u[k]
            perm[k], perm[pivot] = perm[pivot], perm[k]
            for j in range(k):
                l_mat[k][j], l_mat[pivot][j] = l_mat[pivot][j], l_mat[k][j]
        for i in range(k + 1, n):
            factor = u[i][k] / u[k][k]
            l_mat[i][k] = factor
            u[i][k] = 0.0
            for j in range(k + 1, n):
                u[i][j] -= factor * u[k][j]

    return l_mat, u, perm


def lu_solve(l_mat: Matrix, u: Matrix, perm: Sequence[int], b: Sequence[float]) -> List[float]:
    """Solve ``Ax = b`` given the ``PA = LU`` factorization."""
    n = len(b)
    pb = [b[perm[i]] for i in range(n)]
    y = [0.0] * n
    for i in range(n):
        y[i] = pb[i] - sum(l_mat[i][j] * y[j] for j in range(i))
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(u[i][j] * x[j] for j in range(i + 1, n))) / u[i][i]
    return x


if __name__ == "__main__":
    a = [[2.0, 1.0, 1.0], [4.0, -6.0, 0.0], [-2.0, 7.0, 2.0]]
    b = [5.0, -2.0, 9.0]
    l_mat, u, perm = lu_decompose(a)
    x = lu_solve(l_mat, u, perm, b)
    assert [round(v, 10) for v in x] == [1.0, 1.0, 2.0]

    # Verify PA == LU
    for i in range(3):
        for j in range(3):
            lu_ij = sum(l_mat[i][k] * u[k][j] for k in range(3))
            assert abs(lu_ij - a[perm[i]][j]) < 1e-12
