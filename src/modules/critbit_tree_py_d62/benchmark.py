import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        import random
        rng = random.Random(4321 + it)
        tree = CritBitTree()
        for _ in range(120):
            key = bytes(rng.randrange(1, 256) for _ in range(rng.randrange(0, 6)))
            tree.insert(key)
        for _ in range(120):
            tree.contains(b"key")
        sink += len(tree)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"critbit_tree_py_d62 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
