import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        values = [(k * 37) % 101 for k in range(64)]
        sink += count_inversions(values).count
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"count_inversions_merge_d66 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
