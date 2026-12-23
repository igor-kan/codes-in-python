import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += len(arith_encode(b"abracadabra" * 20))
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"arithmetic_range_coding_d73 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
