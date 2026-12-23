import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += saddleback_search([[i + j for j in range(40)] for i in range(40)], 39).probes
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"saddleback_matrix_search_d73 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
