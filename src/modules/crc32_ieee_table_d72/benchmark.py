import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        sink += crc32_checksum(b"123456789").checksum
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"crc32_ieee_table_d72 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
