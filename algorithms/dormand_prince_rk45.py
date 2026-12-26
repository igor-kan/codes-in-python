"""Adaptive Dormand-Prince RK4(5) ODE integrator (DOPRI5).

Uses the 7-stage embedded Runge-Kutta pair with the First-Same-As-Last (FSAL)
property to adapt step size based on local error estimation.
"""

from __future__ import annotations

import math
from typing import Callable, List, Sequence, Tuple

_A = (
    (),
    (1.0 / 5.0,),
    (3.0 / 40.0, 9.0 / 40.0),
    (44.0 / 45.0, -56.0 / 15.0, 32.0 / 9.0),
    (19372.0 / 6561.0, -25360.0 / 2187.0, 64448.0 / 6561.0, -212.0 / 729.0),
    (9017.0 / 3168.0, -355.0 / 33.0, 46732.0 / 5247.0, 49.0 / 176.0, -5103.0 / 18656.0),
    (35.0 / 384.0, 0.0, 500.0 / 1113.0, 125.0 / 192.0, -2187.0 / 6784.0, 11.0 / 84.0),
)
_C = (0.0, 1.0 / 5.0, 3.0 / 10.0, 4.0 / 5.0, 8.0 / 9.0, 1.0, 1.0)
_B5 = (35.0 / 384.0, 0.0, 500.0 / 1113.0, 125.0 / 192.0, -2187.0 / 6784.0, 11.0 / 84.0, 0.0)
_E = (
    71.0 / 57600.0,
    0.0,
    -71.0 / 16695.0,
    71.0 / 1920.0,
    -17253.0 / 339200.0,
    22.0 / 525.0,
    -1.0 / 40.0,
)


def solve_dopri5(
    f: Callable[[float, List[float]], List[float]],
    y0: Sequence[float],
    t0: float,
    t_end: float,
    rtol: float = 1e-7,
    atol: float = 1e-9,
    max_steps: int = 10000,
) -> Tuple[List[float], List[List[float]]]:
    """Solve ``dy/dt = f(t, y)`` adaptively using Dormand-Prince RK4(5)."""
    n = len(y0)
    t = t0
    y = list(y0)
    direction = 1.0 if t_end >= t0 else -1.0
    h = direction * min(abs(t_end - t0) / 10.0, 0.1) if t_end != t0 else 0.0
    ts = [t]
    ys = [list(y)]
    k1 = f(t, y)

    for _ in range(max_steps):
        if direction * (t_end - t) <= 0.0:
            break
        if direction * (t + h - t_end) > 0.0:
            h = t_end - t

        ks: List[List[float]] = [k1]
        for s in range(1, 7):
            a_row = _A[s]
            y_stage = [
                y[i] + h * sum(a_row[j] * ks[j][i] for j in range(s))
                for i in range(n)
            ]
            ks.append(f(t + _C[s] * h, y_stage))

        y_new = [y[i] + h * sum(_B5[j] * ks[j][i] for j in range(6)) for i in range(n)]
        err_sq = 0.0
        for i in range(n):
            err_i = h * sum(_E[j] * ks[j][i] for j in range(7))
            scale = atol + rtol * max(abs(y[i]), abs(y_new[i]))
            err_sq += (err_i / scale) ** 2
        err_norm = math.sqrt(err_sq / n)

        if err_norm <= 1.0:
            t += h
            y = y_new
            k1 = ks[6]
            ts.append(t)
            ys.append(list(y))

        factor = 5.0 if err_norm == 0.0 else min(5.0, max(0.2, 0.9 * (err_norm ** -0.2)))
        h *= factor

    return ts, ys


if __name__ == "__main__":
    # Exponential growth dy/dt = y, y(0) = 1 => y(2) = e^2
    ts, ys = solve_dopri5(lambda t, y: [y[0]], [1.0], 0.0, 2.0, rtol=1e-9, atol=1e-11)
    assert abs(ts[-1] - 2.0) < 1e-12
    assert abs(ys[-1][0] - math.exp(2.0)) < 1e-7

    # Stiff-ish decay y' = -5y
    _, ys_decay = solve_dopri5(lambda t, y: [-5.0 * y[0]], [3.0], 0.0, 1.0, rtol=1e-8, atol=1e-10)
    assert abs(ys_decay[-1][0] - 3.0 * math.exp(-5.0)) < 1e-7
