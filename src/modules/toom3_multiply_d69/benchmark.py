import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += toom3_multiply((1 << 400) + 12345, (1 << 380) + 6789).product & 0xFFFF
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"toom3_multiply_d69 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
