import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        c = LruCachePy(4)
        c.put("x", 7)
        sink += c.get("x") or 0
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"lru_ordered_py_d1224 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
