"""Jacobi eigenvalue algorithm for real symmetric matrices.

Iteratively applies orthogonal Givens rotations to annihilate the largest
off-diagonal entry until the matrix converges to diagonal form.
"""

from __future__ import annotations

import math
from typing import List, Sequence, Tuple

Matrix = List[List[float]]


def jacobi_eigen(
    a: Sequence[Sequence[float]],
    tol: float = 1e-12,
    max_sweeps: int = 100,
) -> Tuple[List[float], Matrix]:
    """Compute eigenvalues and eigenvectors of a real symmetric matrix.

    Returns:
        ``(eigenvalues, eigenvectors)`` sorted by ascending eigenvalue.
        Columns of ``eigenvectors`` are the unit eigenvectors.
    """
    n = len(a)
    mat: Matrix = [list(row) for row in a]
    evecs: Matrix = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

    for _ in range(max_sweeps * n * n):
        # Find largest off-diagonal element
        max_val = 0.0
        p, q = 0, 1 if n > 1 else 0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(mat[i][j]) > max_val:
                    max_val = abs(mat[i][j])
                    p, q = i, j
        if max_val < tol:
            break

        diff = mat[q][q] - mat[p][p]
        if abs(diff) < 1e-30:
            theta = math.pi / 4.0
        else:
            theta = 0.5 * math.atan2(2.0 * mat[p][q], diff)
        c = math.cos(theta)
        s = math.sin(theta)

        app, aqq, apq = mat[p][p], mat[q][q], mat[p][q]
        mat[p][p] = c * c * app - 2.0 * s * c * apq + s * s * aqq
        mat[q][q] = s * s * app + 2.0 * s * c * apq + c * c * aqq
        mat[p][q] = 0.0
        mat[q][p] = 0.0

        for k in range(n):
            if k != p and k != q:
                akp, akq = mat[k][p], mat[k][q]
                mat[k][p] = c * akp - s * akq
                mat[p][k] = mat[k][p]
                mat[k][q] = s * akp + c * akq
                mat[q][k] = mat[k][q]

        for k in range(n):
            vkp, vkq = evecs[k][p], evecs[k][q]
            evecs[k][p] = c * vkp - s * vkq
            evecs[k][q] = s * vkp + c * vkq

    evals = [mat[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda i: evals[i])
    sorted_evals = [evals[i] for i in order]
    sorted_evecs = [[evecs[r][i] for i in order] for r in range(n)]
    return sorted_evals, sorted_evecs


if __name__ == "__main__":
    sym = [[4.0, 1.0, -2.0], [1.0, 2.0, 0.0], [-2.0, 0.0, 3.0]]
    evals, evecs = jacobi_eigen(sym)
    # Check A * v_j == lambda_j * v_j for each eigenpair
    for j in range(3):
        v = [evecs[r][j] for r in range(3)]
        lam = evals[j]
        for i in range(3):
            av_i = sum(sym[i][k] * v[k] for k in range(3))
            assert abs(av_i - lam * v[i]) < 1e-10
    # Trace conservation
    assert abs(sum(evals) - 9.0) < 1e-10
