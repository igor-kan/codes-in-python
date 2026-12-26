"""Thomas algorithm (Tridiagonal Matrix Algorithm / TDMA).

Specialized Gaussian elimination for tridiagonal linear systems ``Ax = d``
running in linear time without forming the dense matrix.

Time complexity: O(n)
Space complexity: O(n)
"""

from __future__ import annotations

from typing import List, Sequence


def thomas_solve(
    lower: Sequence[float],
    diag: Sequence[float],
    upper: Sequence[float],
    rhs: Sequence[float],
) -> List[float]:
    """Solve a tridiagonal system.

    Args:
        lower: Sub-diagonal entries of length ``n - 1``.
        diag: Main diagonal entries of length ``n``.
        upper: Super-diagonal entries of length ``n - 1``.
        rhs: Right-hand side vector of length ``n``.

    Returns:
        Solution vector ``x`` of length ``n``.
    """
    n = len(diag)
    if n == 0:
        return []
    if len(rhs) != n or len(lower) != n - 1 or len(upper) != n - 1:
        raise ValueError("Incompatible tridiagonal vector dimensions")

    c_prime = [0.0] * (n - 1)
    d_prime = [0.0] * n

    if abs(diag[0]) < 1e-15:
        raise ValueError("Zero pivot encountered")
    d_prime[0] = rhs[0] / diag[0]
    if n > 1:
        c_prime[0] = upper[0] / diag[0]

    for i in range(1, n):
        denom = diag[i] - lower[i - 1] * c_prime[i - 1]
        if abs(denom) < 1e-15:
            raise ValueError("Zero pivot encountered")
        d_prime[i] = (rhs[i] - lower[i - 1] * d_prime[i - 1]) / denom
        if i < n - 1:
            c_prime[i] = upper[i] / denom

    x = [0.0] * n
    x[-1] = d_prime[-1]
    for i in range(n - 2, -1, -1):
        x[i] = d_prime[i] - c_prime[i] * x[i + 1]
    return x


if __name__ == "__main__":
    # 1D discrete Poisson matrix with known solution x = [1, 2, 3, 4]
    lower = [-1.0, -1.0, -1.0]
    diag = [2.0, 2.0, 2.0, 2.0]
    upper = [-1.0, -1.0, -1.0]
    x_true = [1.0, 2.0, 3.0, 4.0]
    rhs = [
        diag[0] * x_true[0] + upper[0] * x_true[1],
        lower[0] * x_true[0] + diag[1] * x_true[1] + upper[1] * x_true[2],
        lower[1] * x_true[1] + diag[2] * x_true[2] + upper[2] * x_true[3],
        lower[2] * x_true[2] + diag[3] * x_true[3],
    ]
    x = thomas_solve(lower, diag, upper, rhs)
    for xi, ti in zip(x, x_true):
        assert abs(xi - ti) < 1e-12
