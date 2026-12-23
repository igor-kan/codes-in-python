import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += prim_mst(7, [(0, 1, 4), (0, 2, 1), (1, 2, 2), (1, 3, 5), (2, 3, 8), (2, 4, 10), (3, 4, 2), (3, 5, 6), (4, 5, 3), (5, 6, 7), (4, 6, 1)]).total_weight
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"prim_mst_heap_d73 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
