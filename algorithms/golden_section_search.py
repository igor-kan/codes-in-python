"""Golden-section search for 1D minimization of a unimodal function.

Reuses one interior function evaluation per iteration by placing probes at
golden-ratio proportions within the current bracket ``[a, b]``.
"""

from __future__ import annotations

import math
from typing import Callable, Tuple


def golden_section_minimize(
    func: Callable[[float], float],
    a: float,
    b: float,
    tol: float = 1e-9,
    max_iter: int = 200,
) -> Tuple[float, float]:
    """Minimize unimodal ``func`` on ``[a, b]``, returning ``(x_min, f_min)``."""
    if a >= b:
        raise ValueError("Require a < b")

    inv_phi = (math.sqrt(5.0) - 1.0) / 2.0
    c = b - inv_phi * (b - a)
    d = a + inv_phi * (b - a)
    fc = func(c)
    fd = func(d)

    for _ in range(max_iter):
        if abs(b - a) < tol:
            break
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - inv_phi * (b - a)
            fc = func(c)
        else:
            a, c, fc = c, d, fd
            d = a + inv_phi * (b - a)
            fd = func(d)

    x_min = 0.5 * (a + b)
    return x_min, func(x_min)


if __name__ == "__main__":
    x_min, f_min = golden_section_minimize(lambda x: (x - 2.5) ** 2 + 3.0, -5.0, 10.0)
    assert abs(x_min - 2.5) < 1e-7
    assert abs(f_min - 3.0) < 1e-12

    x_cos, _ = golden_section_minimize(math.cos, 0.0, 6.0)
    assert abs(x_cos - math.pi) < 1e-7
