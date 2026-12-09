import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6807)
        for _ in range(60):
            a = rng.randrange(-60, 61)
            b = rng.randrange(-60, 61)
            result = booth_multiply(a, b)
            self.assertEqual(result.product, a * b)
            bits = max(a.bit_length(), b.bit_length()) + 1
            transitions = 1
            prev = 0
            for i in range(bits):
                cur = (b >> i) & 1
                if cur != prev:
                    transitions += 1
                prev = cur
            self.assertEqual(result.steps, transitions)
            self.assertGreaterEqual(result.steps, 1)

if __name__ == "__main__":
    unittest.main()
