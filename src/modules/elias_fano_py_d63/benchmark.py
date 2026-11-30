import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        values = [i * 3 for i in range(256)]
        ef = EliasFano(values)
        value = ef.predecessor((it * 37) % 768)
        if value is not None:
            sink += value
        sink += ef.rank_le((it * 53) % 768)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"elias_fano_py_d63 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
