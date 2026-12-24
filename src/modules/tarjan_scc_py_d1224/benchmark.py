import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += kosaraju_scc(5, [(0,1),(1,2),(2,0),(2,3),(3,4)]).count
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"tarjan_scc_py_d1224 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
