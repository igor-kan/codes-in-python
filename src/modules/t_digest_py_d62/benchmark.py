import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        digest = TDigest(100.0)
        for value in range(2000):
            digest.add(float((value * 97) % 1000))
        sink += int(digest.quantile(0.5))
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"t_digest_py_d62 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
