import time
from core import *

def run_benchmark() -> None:
    t0 = time.perf_counter_ns()
    sink = 0
    for it in range(100):
        words = ["alpha", "alpine", "beta", "betamax", "gamma", "gambit", "delta"]
        trie = DoubleArrayTrie()
        for word in words:
            trie.insert(word)
        for word in words:
            trie.insert(word)
        sink += trie.longest_prefix("alphabet")
        sink += trie.longest_prefix("betamaximal")
    ms = (time.perf_counter_ns() - t0) / 1e6
    print(f"double_array_trie_py_d63 ms={ms:.3f} sink={sink}")

if __name__ == "__main__":
    run_benchmark()
