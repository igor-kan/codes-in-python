import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += sor_solve([[4.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]], [6.0, 10.0, 8.0], 1.0, 1e-9, 300).iterations
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"sor_relaxation_d68 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
