import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += int(round(lu_determinant([[4.0, 3.0, 2.0, 1.0], [3.0, 2.0, 1.0, 4.0], [2.0, 1.0, 4.0, 3.0], [1.0, 4.0, 3.0, 2.0]])))
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"lu_pivot_determinant_d72 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
