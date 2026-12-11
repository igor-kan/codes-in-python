import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6901)
        for _ in range(60):
            n = rng.randrange(0, 12)
            data = [rng.randrange(-20, 21) for _ in range(n)]
            res = pancake_sort(data)
            self.assertEqual(res.values, sorted(data))
            replay = list(data)
            for k in res.flips:
                self.assertGreaterEqual(k, 2)
                self.assertLessEqual(k, max(2, n))
                replay[:k] = replay[:k][::-1]
            self.assertEqual(replay, sorted(data))
            self.assertLessEqual(len(res.flips), 2 * max(0, n - 1))

if __name__ == "__main__":
    unittest.main()
