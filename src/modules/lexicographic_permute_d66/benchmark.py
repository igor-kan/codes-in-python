import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += permutation_rank(kth_permutation(8, 20000))
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"lexicographic_permute_d66 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
