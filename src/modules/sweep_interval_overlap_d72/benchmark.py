import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += max_interval_overlap([(0, 10), (1, 5), (2, 6), (7, 9)]).max_overlap
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"sweep_interval_overlap_d72 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
