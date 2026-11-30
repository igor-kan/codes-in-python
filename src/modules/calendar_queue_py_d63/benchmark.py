import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        q = CalendarQueue(8)
        for i in range(32):
            q.add(it * 32 + i, i)
        while len(q) > 0:
            event = q.pop()
            if event is not None:
                sink += event[0]
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"calendar_queue_py_d63 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
