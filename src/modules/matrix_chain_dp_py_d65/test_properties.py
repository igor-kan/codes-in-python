import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import functools
        import random
        rng = random.Random(6506)
        for _ in range(40):
            n = rng.randrange(1, 6)
            dims = [rng.randrange(1, 12) for _ in range(n + 1)]
            result = matrix_chain_order(dims)
            @functools.lru_cache(maxsize=None)
            def best(i, j):
                if i == j:
                    return 0
                return min(
                    best(i, k) + best(k + 1, j) + dims[i] * dims[k + 1] * dims[j + 1]
                    for k in range(i, j)
                )
            self.assertEqual(result.cost, best(0, n - 1))
            for i in range(n):
                for j in range(i + 1, n):
                    self.assertTrue(i <= result.split[i][j] < j)
            text = matrix_chain_order_string(dims)
            self.assertEqual(text.count("A"), n)

if __name__ == "__main__":
    unittest.main()
