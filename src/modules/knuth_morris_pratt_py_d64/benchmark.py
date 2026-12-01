import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        hay = "ab" * 128
        sink += len(kmp_search(hay, "abab"))
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"knuth_morris_pratt_py_d64 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
