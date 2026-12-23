import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += int(kmeans_lloyd([(0.0,0.0),(1.0,0.0),(9.0,9.0),(10.0,9.0)], 2).inertia)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"k_means_lloyd_d1223 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
