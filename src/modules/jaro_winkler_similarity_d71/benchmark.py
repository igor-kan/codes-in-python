import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += int(jaro_winkler_similarity("MARTHA", "MARHTA") * 1000)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"jaro_winkler_similarity_d71 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
