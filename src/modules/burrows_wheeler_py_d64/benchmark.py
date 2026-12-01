import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        bw_text = "the quick brown fox" * 2
        bw_t, bw_p = bwt_transform(bw_text)
        sink += len(bwt_inverse(bw_t, bw_p))
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"burrows_wheeler_py_d64 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
