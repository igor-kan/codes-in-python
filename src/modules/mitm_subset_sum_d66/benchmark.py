import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        values = [(k * 7) % 23 for k in range(20)]
        sink += mitm_subset_sum(values, 50).closest
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"mitm_subset_sum_d66 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
