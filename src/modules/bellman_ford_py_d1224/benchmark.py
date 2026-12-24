import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += int(bellman_ford(4, 0, [(0,1,2),(1,2,-1),(2,3,3)]).distances[3])
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"bellman_ford_py_d1224 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
