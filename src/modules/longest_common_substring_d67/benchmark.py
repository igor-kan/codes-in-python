import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        a = "abacabadabacaba" * 4
        sink += longest_common_substring(a, "xabacabae" * 4).length
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"longest_common_substring_d67 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
