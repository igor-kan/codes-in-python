import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        avl = AVLMap()
        for k in range(64):
            avl.put((k * 29) % 97, k)
        sink += len(avl)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"avl_tree_map_py_d65 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
