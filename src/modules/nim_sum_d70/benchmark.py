import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += analyze_nim([7, 11, 13, 17]).nim_sum
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"nim_sum_d70 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
