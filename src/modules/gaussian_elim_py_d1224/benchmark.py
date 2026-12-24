import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += int(solve_linear_pp([[2.0, 1.0], [1.0, 3.0]], [5.0, 10.0]).x[1])
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"gaussian_elim_py_d1224 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
