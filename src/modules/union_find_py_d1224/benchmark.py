import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        d = DisjointSetPy(8)
        d.union(0, 1)
        sink += d.components
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"union_find_py_d1224 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
