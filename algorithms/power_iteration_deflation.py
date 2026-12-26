"""Power iteration with Hotelling deflation for dominant eigenpairs of symmetric matrices."""

from __future__ import annotations

import math
from typing import List, Sequence, Tuple


def power_iteration(
    a: Sequence[Sequence[float]],
    tol: float = 1e-12,
    max_iter: int = 1000,
) -> Tuple[float, List[float]]:
    """Compute the dominant eigenvalue and unit eigenvector of matrix ``A``."""
    n = len(a)
    v = [1.0 / math.sqrt(n)] * n
    lam_old = 0.0

    for _ in range(max_iter):
        w = [sum(a[i][j] * v[j] for j in range(n)) for i in range(n)]
        norm = math.sqrt(sum(x * x for x in w))
        if norm == 0.0:
            return 0.0, v
        v = [x / norm for x in w]
        av = [sum(a[i][j] * v[j] for j in range(n)) for i in range(n)]
        lam = sum(v[i] * av[i] for i in range(n))
        res_norm = math.sqrt(sum((av[i] - lam * v[i]) ** 2 for i in range(n)))
        if res_norm < tol:
            return lam, v
        lam_old = lam

    return lam_old, v


def top_k_eigenpairs_symmetric(
    a: Sequence[Sequence[float]],
    k: int,
    tol: float = 1e-11,
) -> List[Tuple[float, List[float]]]:
    """Extract the ``k`` largest-magnitude eigenpairs of a symmetric matrix via deflation."""
    n = len(a)
    work = [list(row) for row in a]
    pairs: List[Tuple[float, List[float]]] = []
    for _ in range(min(k, n)):
        lam, v = power_iteration(work, tol=tol)
        pairs.append((lam, v))
        for i in range(n):
            for j in range(n):
                work[i][j] -= lam * v[i] * v[j]
    return pairs


if __name__ == "__main__":
    sym = [[5.0, 2.0, 0.0], [2.0, 3.0, 1.0], [0.0, 1.0, 1.0]]
    pairs = top_k_eigenpairs_symmetric(sym, 3)
    for lam, v in pairs:
        for i in range(3):
            av_i = sum(sym[i][j] * v[j] for j in range(3))
            assert abs(av_i - lam * v[i]) < 1e-8
    assert abs(sum(lam for lam, _ in pairs) - 9.0) < 1e-8
