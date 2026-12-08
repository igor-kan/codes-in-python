import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6601)
        for case in range(25):
            n = rng.randrange(2, 7)
            m = rng.randrange(0, 9)
            edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(m)]
            edges = [(u, v) for u, v in edges if u != v]
            expected = brute_force_min_cut(n, edges)
            result = karger_min_cut(n, edges, trials=200, seed=case + 7)
            self.assertEqual(result.cut, expected)
            self.assertEqual(result.trials, 200)

if __name__ == "__main__":
    unittest.main()
