import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6902)
        for _ in range(40):
            abits = rng.randrange(0, 900)
            bbits = rng.randrange(0, 900)
            a = rng.getrandbits(abits) if abits else 0
            b = rng.getrandbits(bbits) if bbits else 0
            if rng.random() < 0.5:
                a = -a
            if rng.random() < 0.5:
                b = -b
            res = toom3_multiply(a, b)
            self.assertEqual(res.product, a * b)
            self.assertGreaterEqual(res.levels, 0)

if __name__ == "__main__":
    unittest.main()
