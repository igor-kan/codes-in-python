import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        ds = DisjointSet(64)
        for k in range(63):
            ds.union(k, k + 1)
        sink += ds.stats().components
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"disjoint_set_union_py_d65 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
