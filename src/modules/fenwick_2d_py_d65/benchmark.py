import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        fw = Fenwick2D(24, 24)
        for k in range(64):
            fw.update(k % 24, (k * 5) % 24, k)
        sink += fw.rect(0, 0, 24, 24)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"fenwick_2d_py_d65 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
