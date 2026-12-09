import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += shoelace_area([(0, 0), (6, 0), (6, 4), (2, 7), (0, 4)]).area2
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"shoelace_polygon_area_d68 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
