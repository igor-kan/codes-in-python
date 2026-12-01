import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(20261201)
        for _ in range(30):
            n = rng.randrange(2, 20000)
            factors = factorize(n)
            product = 1
            for f in factors:
                self.assertTrue(is_prime(f))
                product *= f
            self.assertEqual(product, n)
            self.assertEqual(factors, sorted(factors))

if __name__ == "__main__":
    unittest.main()
