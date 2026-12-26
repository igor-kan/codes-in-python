"""Classical 4th-order Runge-Kutta (RK4) ODE system integrator.

Solves initial value problems of the form ``dy/dt = f(t, y)`` with fixed
step size ``dt``.

Global truncation error: O(dt^4)
Local truncation error: O(dt^5)
"""

from __future__ import annotations

import math
from typing import Callable, List, Sequence, Tuple


def rk4_step(
    f: Callable[[float, List[float]], List[float]],
    t: float,
    y: Sequence[float],
    dt: float,
) -> List[float]:
    """Advance an ODE state vector ``y`` by one RK4 step of size ``dt``."""
    n = len(y)
    y0 = list(y)
    k1 = f(t, y0)
    k2 = f(t + 0.5 * dt, [y0[i] + 0.5 * dt * k1[i] for i in range(n)])
    k3 = f(t + 0.5 * dt, [y0[i] + 0.5 * dt * k2[i] for i in range(n)])
    k4 = f(t + dt, [y0[i] + dt * k3[i] for i in range(n)])
    return [y0[i] + (dt / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(n)]


def rk4_integrate(
    f: Callable[[float, List[float]], List[float]],
    y0: Sequence[float],
    t0: float,
    t_end: float,
    steps: int,
) -> Tuple[List[float], List[List[float]]]:
    """Integrate ``dy/dt = f(t, y)`` from ``t0`` to ``t_end`` using ``steps`` steps."""
    if steps < 1:
        raise ValueError("steps must be >= 1")
    dt = (t_end - t0) / steps
    ts = [t0]
    ys = [list(y0)]
    t = t0
    y = list(y0)
    for _ in range(steps):
        y = rk4_step(f, t, y, dt)
        t += dt
        ts.append(t)
        ys.append(y)
    return ts, ys


if __name__ == "__main__":
    # Harmonic oscillator: y'' = -y => y0' = y1, y1' = -y0
    def oscillator(t: float, y: List[float]) -> List[float]:
        return [y[1], -y[0]]

    ts, ys = rk4_integrate(oscillator, [1.0, 0.0], 0.0, 2.0 * math.pi, steps=200)
    assert abs(ys[-1][0] - 1.0) < 1e-6
    assert abs(ys[-1][1] - 0.0) < 1e-6
    # Verify energy conservation
    e_end = 0.5 * (ys[-1][0] ** 2 + ys[-1][1] ** 2)
    assert abs(e_end - 0.5) < 1e-6
    assert len(ts) == 201
