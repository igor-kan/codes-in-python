import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6906)
        for _ in range(15):
            iters = rng.randrange(1, 6)
            res = borwein_pi(iters)
            self.assertEqual(res.iterations, iters)
            self.assertGreater(res.pi, 3.0)
            self.assertLess(res.pi, 3.5)
            self.assertAlmostEqual(res.error, abs(res.pi - math.pi), places=15)
            if iters >= 1:
                self.assertLess(res.error, 1e-3)
            if iters >= 2:
                self.assertLess(res.error, 1e-9)

if __name__ == "__main__":
    unittest.main()
