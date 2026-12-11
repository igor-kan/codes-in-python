import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += len(pancake_sort([9, 3, 7, 1, 5, 8, 2, 6, 4]).flips)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"pancake_sort_flips_d69 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
