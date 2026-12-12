import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import math
        import random
        rng = random.Random(7001)
        for n in range(1, 8):
            base = list(range(n))
            total = math.factorial(n)
            for _ in range(5):
                perm = base[:]
                rng.shuffle(perm)
                res = permutation_rank(perm)
                self.assertEqual(res.size, n)
                self.assertGreaterEqual(res.rank, 0)
                self.assertLess(res.rank, total)
                self.assertEqual(permutation_unrank(n, res.rank).perm, perm)
                chosen = rng.randrange(total)
                self.assertEqual(permutation_rank(permutation_unrank(n, chosen).perm).rank, chosen)

if __name__ == "__main__":
    unittest.main()
