import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += int(newton_poly_root([1.0, 0.0, -9.0], 2.0).x * 100)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"newton_poly_root_d1223 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
