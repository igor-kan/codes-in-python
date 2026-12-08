import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        text = "abcabcabcabc" * 8
        sink += horspool_search("abcabc", text).matches
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"boyer_moore_horspool_d66 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
