import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += min_coin_change([1, 3, 4, 7, 11], 200).coins
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"min_coin_change_d67 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
