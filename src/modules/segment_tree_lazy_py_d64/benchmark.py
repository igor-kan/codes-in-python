import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sg = LazySegmentTree(list(range(32)))
        sg.range_add(0, 32, 1)
        sink += sg.range_sum(0, 32)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"segment_tree_lazy_py_d64 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
