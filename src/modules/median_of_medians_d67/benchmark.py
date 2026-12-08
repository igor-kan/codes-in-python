import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        vals = [(k * 37 + 11) % 97 for k in range(64)]
        sink += median_of_medians_kth(vals, 31).value
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"median_of_medians_d67 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
