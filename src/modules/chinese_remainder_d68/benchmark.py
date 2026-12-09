import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += chinese_remainder([2, 3, 2, 5], [3, 5, 7, 11]).value
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"chinese_remainder_d68 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
