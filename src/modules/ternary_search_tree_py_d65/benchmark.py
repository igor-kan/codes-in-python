import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        tst = TernarySearchTree()
        for k in range(48):
            tst.insert("w" + str(k % 12) + "x" * (k % 3))
        sink += len(tst)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"ternary_search_tree_py_d65 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
