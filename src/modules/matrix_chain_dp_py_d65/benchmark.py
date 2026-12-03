import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        result = matrix_chain_order([(k % 7) + 2 for k in range(9)])
        sink += result.cost
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"matrix_chain_dp_py_d65 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
