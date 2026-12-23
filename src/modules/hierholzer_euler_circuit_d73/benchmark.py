import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += len(euler_circuit(10, [(i, (i + 1) % 10) for i in range(10)]).circuit)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"hierholzer_euler_circuit_d73 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
