import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += winding_number((2.5, 2.5), [(0.0, 0.0), (5.0, 0.0), (5.0, 5.0), (0.0, 5.0)]).winding
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"winding_number_polygon_d69 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
