import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        res = crt_solve([Congruence(2, 3), Congruence(3, 5), Congruence(2, 7)])
        sink += res.rem if res else 0
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"chinese_rem_py_d1223 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
