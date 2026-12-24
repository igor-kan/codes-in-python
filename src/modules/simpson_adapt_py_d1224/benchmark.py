import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += int(adaptive_simpson(math.cos, 0.0, math.pi / 2.0).value * 1000)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"simpson_adapt_py_d1224 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
