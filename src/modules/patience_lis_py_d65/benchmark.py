import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        values = [(k * 37) % 101 for k in range(64)]
        sink += lis_length(values)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"patience_lis_py_d65 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
