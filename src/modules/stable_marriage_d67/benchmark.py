import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        prefs = [[(i + k) % 24 for k in range(24)] for i in range(24)]
        sink += len(stable_marriage(prefs, prefs).pairs)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"stable_marriage_d67 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
