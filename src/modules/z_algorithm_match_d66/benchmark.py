import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        text = "abacabadabacaba" * 8
        sink += z_search("abacaba", text).matches
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"z_algorithm_match_d66 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
