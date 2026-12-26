"""Brent's method for 1D root finding on a bracketed interval.

Combines bisection, the secant method, and inverse quadratic interpolation
to guarantee convergence while achieving superlinear speed near simple roots.
"""

from __future__ import annotations

import math
from typing import Callable


def brentq(
    func: Callable[[float], float],
    a: float,
    b: float,
    tol: float = 1e-12,
    max_iter: int = 100,
) -> float:
    """Find a root of ``func`` in ``[a, b]`` where ``func(a)`` and ``func(b)`` differ in sign."""
    fa = func(a)
    fb = func(b)
    if fa == 0.0:
        return a
    if fb == 0.0:
        return b
    if fa * fb > 0.0:
        raise ValueError("Root must be bracketed: func(a) and func(b) must have opposite signs")

    if abs(fa) < abs(fb):
        a, b = b, a
        fa, fb = fb, fa

    c, fc = a, fa
    d = b - a
    mflag = True

    for _ in range(max_iter):
        if fb == 0.0 or abs(b - a) < tol:
            return b

        if fa != fc and fb != fc:
            # Inverse quadratic interpolation
            s = (
                a * fb * fc / ((fa - fb) * (fa - fc))
                + b * fa * fc / ((fb - fa) * (fb - fc))
                + c * fa * fb / ((fc - fa) * (fc - fb))
            )
        else:
            # Secant method
            s = b - fb * (b - a) / (fb - fa)

        lo, hi = (3.0 * a + b) / 4.0, b
        if lo > hi:
            lo, hi = hi, lo

        cond1 = not (lo <= s <= hi)
        cond2 = mflag and abs(s - b) >= abs(b - c) / 2.0
        cond3 = (not mflag) and abs(s - b) >= abs(c - d) / 2.0
        cond4 = mflag and abs(b - c) < tol
        cond5 = (not mflag) and abs(c - d) < tol

        if cond1 or cond2 or cond3 or cond4 or cond5:
            s = 0.5 * (a + b)
            mflag = True
        else:
            mflag = False

        fs = func(s)
        d = c
        c, fc = b, fb

        if fa * fs < 0.0:
            b, fb = s, fs
        else:
            a, fa = s, fs

        if abs(fa) < abs(fb):
            a, b = b, a
            fa, fb = fb, fa

    raise RuntimeError("Brent's method did not converge within max_iter")


if __name__ == "__main__":
    root_cos = brentq(math.cos, 0.0, 3.0)
    assert abs(root_cos - math.pi / 2.0) < 1e-12

    root_poly = brentq(lambda x: x**3 - x - 2.0, 1.0, 2.0)
    assert abs(root_poly**3 - root_poly - 2.0) < 1e-12
    assert abs(root_poly - 1.5213797068045676) < 1e-12
