import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        edges = [(u, v, (u * 7 + v * 3) % 9 + 1) for u in range(8) for v in range(8) if u != v]
        sink += len(yen_k_shortest(8, edges, 0, 7, 3))
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"yen_k_shortest_d67 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
