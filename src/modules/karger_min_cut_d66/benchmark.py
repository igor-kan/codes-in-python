import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        edges = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3)]
        sink += karger_min_cut(6, edges, trials=6, seed=it).cut
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"karger_min_cut_d66 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
