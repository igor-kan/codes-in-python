import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += convex_hull([(0,0),(5,0),(5,5),(0,5),(2,3)]).area2x
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"convex_hull_py_d1224 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
