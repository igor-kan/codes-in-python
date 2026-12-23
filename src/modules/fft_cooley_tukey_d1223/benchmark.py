import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += sum(poly_convolve([1, 2, 3, 4], [5, 6, 7, 8]).coeffs)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"fft_cooley_tukey_d1223 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
