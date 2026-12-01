import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        lc = LRUKCache(8, 2)
        for k in range(32):
            lc.put((k * 7) % 40, k)
        sink += len(lc)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"lru_k_cache_py_d64 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
