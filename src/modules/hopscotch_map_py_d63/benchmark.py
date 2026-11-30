import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        m = HopscotchMap(8)
        for i in range(64):
            m.put(it * 64 + i, i)
        value = m.get(it * 64)
        sink += 0 if value is None else value
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"hopscotch_map_py_d63 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
