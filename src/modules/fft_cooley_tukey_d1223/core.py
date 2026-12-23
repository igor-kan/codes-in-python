from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def fft_radix2(buf: List[complex], invert: bool = False) -> List[complex]:
    a = list(buf)
    n = len(a)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    length = 2
    while length <= n:
        ang = 2.0 * math.pi / length * (-1.0 if invert else 1.0)
        wlen = complex(math.cos(ang), math.sin(ang))
        for i in range(0, n, length):
            w = 1.0 + 0.0j
            half = length // 2
            for k in range(half):
                u = a[i + k]
                v = a[i + k + half] * w
                a[i + k] = u + v
                a[i + k + half] = u - v
                w *= wlen
        length <<= 1
    if invert:
        a = [z / n for z in a]
    return a


def poly_convolve(p: List[int], q: List[int]) -> PolyProduct:
    if not p or not q:
        raise ValidationError("polynomials must be non-empty")
    need = len(p) + len(q) - 1
    n = 1
    while n < need:
        n <<= 1
    fa = [complex(x, 0.0) for x in p] + [0.0j] * (n - len(p))
    fb = [complex(x, 0.0) for x in q] + [0.0j] * (n - len(q))
    fa = fft_radix2(fa, False)
    fb = fft_radix2(fb, False)
    fc = [fa[i] * fb[i] for i in range(n)]
    inv = fft_radix2(fc, True)
    return PolyProduct(coeffs=tuple(int(round(inv[i].real)) for i in range(need)))
