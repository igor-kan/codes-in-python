import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sp = fit_natural_spline([0.0, 1.0, 2.0, 3.0], [0.0, 1.0, 0.0, 1.0])
        sink += int(eval_spline(sp, 1.5) * 100)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"cubic_spline_py_d1223 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
