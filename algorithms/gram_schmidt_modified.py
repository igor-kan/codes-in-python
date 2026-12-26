"""Modified Gram-Schmidt (MGS) orthonormalization.

Numerically superior variant of classical Gram-Schmidt that orthogonalizes
remaining vectors immediately against each newly normalized basis vector.

Time complexity: O(m * n^2) for ``n`` vectors in ``R^m``.
"""

from __future__ import annotations

import math
from typing import List, Sequence


def modified_gram_schmidt(vectors: Sequence[Sequence[float]], tol: float = 1e-12) -> List[List[float]]:
    """Orthonormalize a list of vectors using Modified Gram-Schmidt."""
    if not vectors:
        return []
    dim = len(vectors[0])
    basis: List[List[float]] = []
    work: List[List[float]] = [list(v) for v in vectors]

    for i in range(len(work)):
        vi = work[i]
        if len(vi) != dim:
            raise ValueError("All vectors must have the same dimension")
        norm = math.sqrt(sum(x * x for x in vi))
        if norm < tol:
            continue
        qi = [x / norm for x in vi]
        basis.append(qi)
        for j in range(i + 1, len(work)):
            vj = work[j]
            proj = sum(q * x for q, x in zip(qi, vj))
            for k in range(dim):
                vj[k] -= proj * qi[k]

    return basis


if __name__ == "__main__":
    vecs = [[1.0, 1.0, 0.0], [1.0, 0.0, 1.0], [0.0, 1.0, 1.0]]
    basis = modified_gram_schmidt(vecs)
    assert len(basis) == 3
    for i in range(3):
        for j in range(3):
            dot = sum(basis[i][k] * basis[j][k] for k in range(3))
            assert abs(dot - (1.0 if i == j else 0.0)) < 1e-12

    # Linearly dependent input drops the redundant vector
    dep = modified_gram_schmidt([[1.0, 0.0], [2.0, 0.0], [0.0, 3.0]])
    assert len(dep) == 2
