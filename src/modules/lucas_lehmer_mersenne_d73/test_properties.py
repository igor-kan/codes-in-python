import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random

        def is_prime_u64(n: int) -> bool:
            if n < 2:
                return False
            for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
                if n % prime == 0:
                    return n == prime
            d = n - 1
            shifts = 0
            while d % 2 == 0:
                d //= 2
                shifts += 1
            for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
                if base % n == 0:
                    continue
                x = pow(base, d, n)
                if x == 1 or x == n - 1:
                    continue
                for _ in range(shifts - 1):
                    x = (x * x) % n
                    if x == n - 1:
                        break
                else:
                    return False
            return True

        rng = random.Random(7303)
        exponents = list(range(2, 32))
        for _ in range(15):
            exponents.append(rng.randrange(32, 62))
        for p in exponents:
            result = lucas_lehmer(p)
            self.assertEqual(result.exponent, p)
            self.assertEqual(result.mersenne, (1 << p) - 1)
            self.assertEqual(result.is_prime, is_prime_u64(result.mersenne))
            if p == 2 or p % 2 == 0:
                self.assertEqual(result.iterations, 0)
            else:
                self.assertEqual(result.iterations, p - 2)

if __name__ == "__main__":
    unittest.main()
