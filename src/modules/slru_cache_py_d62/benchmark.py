import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        cache = SegmentedLruCache(32, 0.75)
        for step in range(400):
            key = (it * 31 + step * 7) % 64
            if step % 3 == 0:
                cache.put(key, step)
            else:
                cache.get(key, 0)
        sink += cache.hits + len(cache)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"slru_cache_py_d62 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
