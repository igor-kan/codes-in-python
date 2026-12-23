import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += build_and_count_ac(["he", "she", "his", "hers"], "ahishers")
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"aho_corasick_py_d1223 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
