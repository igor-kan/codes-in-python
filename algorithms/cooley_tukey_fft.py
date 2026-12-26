"""Iterative Cooley-Tukey radix-2 Fast Fourier Transform (FFT) and inverse FFT.

Uses in-place bit-reversal permutation followed by butterfly stages.
Requires input length to be a power of 2.

Time complexity: O(n log n)
Space complexity: O(n)
"""

from __future__ import annotations

import cmath
import math
from typing import List, Sequence


def fft(signal: Sequence[complex], inverse: bool = False) -> List[complex]:
    """Compute the discrete Fourier transform (or inverse) via radix-2 Cooley-Tukey."""
    n = len(signal)
    if n == 0:
        return []
    if n & (n - 1) != 0:
        raise ValueError("Input length must be a power of 2")

    a: List[complex] = [complex(v) for v in signal]
    # Bit-reversal permutation
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]

    sign = 2.0 if inverse else -2.0
    length = 2
    while length <= n:
        half = length // 2
        angle = sign * math.pi / length
        w_len = cmath.exp(1j * angle)
        for start in range(0, n, length):
            w = 1.0 + 0.0j
            for k in range(half):
                u = a[start + k]
                v = a[start + k + half] * w
                a[start + k] = u + v
                a[start + k + half] = u - v
                w *= w_len
        length <<= 1

    if inverse:
        a = [val / n for val in a]
    return a


if __name__ == "__main__":
    n = 16
    # Pure cosine wave at bin k = 3
    sig = [math.cos(2.0 * math.pi * 3 * i / n) for i in range(n)]
    spec = fft(sig)
    assert abs(spec[3] - n / 2.0) < 1e-10
    assert abs(spec[n - 3] - n / 2.0) < 1e-10
    for k in range(n):
        if k not in (3, n - 3):
            assert abs(spec[k]) < 1e-10

    reconstructed = fft(spec, inverse=True)
    for orig, rec in zip(sig, reconstructed):
        assert abs(orig - rec.real) < 1e-10 and abs(rec.imag) < 1e-10
