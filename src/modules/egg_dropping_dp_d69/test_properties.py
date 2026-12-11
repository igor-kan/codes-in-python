import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        def slow(eggs, floors):
            dp = [[0] * (floors + 1) for _ in range(eggs + 1)]
            for k in range(1, floors + 1):
                dp[1][k] = k
            for e in range(2, eggs + 1):
                for k in range(1, floors + 1):
                    best = k
                    for x in range(1, k + 1):
                        cand = 1 + max(dp[e - 1][x - 1], dp[e][k - x])
                        if cand < best:
                            best = cand
                    dp[e][k] = best
            return dp[eggs][floors]
        rng = random.Random(6905)
        for _ in range(25):
            eggs = rng.randrange(1, 4)
            floors = rng.randrange(0, 40)
            res = egg_drop_min_trials(eggs, floors)
            self.assertEqual(res.trials, slow(eggs, floors))
            self.assertGreaterEqual(res.capacity, floors)

if __name__ == "__main__":
    unittest.main()
