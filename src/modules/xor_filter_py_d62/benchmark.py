import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        keys = [b"bench-" + str(i).encode() for i in range(200)]
        filt = XorFilter(keys)
        for key in keys:
            filt.contains(key)
        sink += filt.stats().slots
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"xor_filter_py_d62 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
