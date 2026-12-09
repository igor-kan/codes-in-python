import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6804)
        limit = 120
        phi = totient_sieve(limit).phi
        for n in range(1, limit + 1):
            total = 0
            d = 1
            while d * d <= n:
                if n % d == 0:
                    total += phi[d]
                    if d != n // d:
                        total += phi[n // d]
                d += 1
            self.assertEqual(total, n)
        for _ in range(20):
            p = rng.randrange(2, 200)
            prime = p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))
            if prime:
                self.assertEqual(totient_sieve(p).phi[p], p - 1)

if __name__ == "__main__":
    unittest.main()
