import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        formula = [(1, 2, 3), (-1, 2), (-2, 3), (-3, 1)]
        result = solve_cnf(formula, 3)
        sink += result.decisions + (1 if result.satisfiable else 0)
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"dpll_sat_py_d62 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
