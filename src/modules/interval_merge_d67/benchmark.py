import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        ivs = [((k * 7) % 50, (k * 7) % 50 + 5) for k in range(40)]
        sink += merge_intervals(ivs).merged_count
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"interval_merge_d67 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
