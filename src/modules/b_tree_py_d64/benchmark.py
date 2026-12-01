import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        bt = BTree(2)
        for k in range(64):
            bt.insert((k * 37) % 100)
        sink += len(bt)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"b_tree_py_d64 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
