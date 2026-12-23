import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += hungarian_solve([[9, 2, 7], [6, 4, 3], [5, 8, 1]]).min_cost
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"hungarian_py_d1223 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
