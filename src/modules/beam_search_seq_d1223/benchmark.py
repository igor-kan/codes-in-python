import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += beam_search_decode([[-0.1, -1.0], [-0.2, -0.5]], 2)[0].tokens[0]
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"beam_search_seq_d1223 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
