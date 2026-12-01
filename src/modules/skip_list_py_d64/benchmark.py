import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sk = SkipList(1)
        for k in range(48):
            sk.put((k * 13) % 97, k)
        sink += len(sk)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"skip_list_py_d64 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
