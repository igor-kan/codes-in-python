import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += egg_drop_min_trials(3, 200).trials
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"egg_dropping_dp_d69 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
