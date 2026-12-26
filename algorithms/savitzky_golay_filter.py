"""Savitzky-Golay smoothing and differentiation filter in pure Python.

Fits a low-degree polynomial over a sliding window of odd length using least
squares (via normal equations) to compute convolution coefficients.
"""

from __future__ import annotations

import math
from typing import List, Sequence


def _invert_matrix(a: List[List[float]]) -> List[List[float]]:
    n = len(a)
    aug = [a[i][:] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot] = aug[pivot], aug[col]
        pv = aug[col][col]
        for j in range(2 * n):
            aug[col][j] /= pv
        for r in range(n):
            if r != col:
                factor = aug[r][col]
                for j in range(2 * n):
                    aug[r][j] -= factor * aug[col][j]
    return [row[n:] for row in aug]


def savitzky_golay_coeffs(window_size: int, poly_order: int, deriv: int = 0) -> List[float]:
    """Compute convolution weights for a Savitzky-Golay filter."""
    if window_size % 2 == 0 or window_size < 3:
        raise ValueError("window_size must be an odd integer >= 3")
    if poly_order >= window_size or poly_order < 0:
        raise ValueError("poly_order must satisfy 0 <= poly_order < window_size")
    if deriv < 0 or deriv > poly_order:
        raise ValueError("deriv must satisfy 0 <= deriv <= poly_order")

    half = window_size // 2
    m = poly_order + 1
    # Vandermonde matrix A[i][j] = offset_i ** j
    offsets = list(range(-half, half + 1))
    ata = [[0.0] * m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            ata[i][j] = sum(float(t ** (i + j)) for t in offsets)

    ata_inv = _invert_matrix(ata)
    scale = float(math.factorial(deriv))
    coeffs: List[float] = []
    for t in offsets:
        val = sum(ata_inv[deriv][j] * (t**j) for j in range(m))
        coeffs.append(scale * val)
    return coeffs


def savitzky_golay_filter(
    signal: Sequence[float],
    window_size: int,
    poly_order: int,
    deriv: int = 0,
) -> List[float]:
    """Apply Savitzky-Golay filter across the interior of ``signal``."""
    if len(signal) < window_size:
        raise ValueError("signal length must be >= window_size")
    coeffs = savitzky_golay_coeffs(window_size, poly_order, deriv=deriv)
    half = window_size // 2
    out: List[float] = []
    for center in range(half, len(signal) - half):
        acc = sum(c * signal[center - half + k] for k, c in enumerate(coeffs))
        out.append(acc)
    return out


if __name__ == "__main__":
    # Exact reproduction of a quadratic signal with smoothing
    sig = [2.0 * x * x - 3.0 * x + 5.0 for x in range(15)]
    smoothed = savitzky_golay_filter(sig, window_size=5, poly_order=2, deriv=0)
    for idx, val in enumerate(smoothed):
        assert abs(val - sig[idx + 2]) < 1e-10

    # Exact first derivative 4x - 3
    d1 = savitzky_golay_filter(sig, window_size=5, poly_order=2, deriv=1)
    for idx, val in enumerate(d1):
        x = idx + 2
        assert abs(val - (4.0 * x - 3.0)) < 1e-10

    # Sum of smoothing weights is 1
    assert abs(sum(savitzky_golay_coeffs(7, 3, 0)) - 1.0) < 1e-12
