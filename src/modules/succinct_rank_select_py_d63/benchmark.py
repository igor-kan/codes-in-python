import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        bv = SuccinctBitVector([1 if i % 5 == 0 else 0 for i in range(4096)])
        sink += bv.rank1((it * 67) % 4097)
        sink += bv.select1((it * 13) % bv.count())
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"succinct_rank_select_py_d63 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
