import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7206)
        for _ in range(60):
            degree = rng.randrange(1, 6)
            coeffs = [rng.randrange(-5, 6) for _ in range(degree + 1)]
            if coeffs[0] == 0:
                coeffs[0] = 1
            root = rng.randrange(-4, 5)
            result = synthetic_divide(coeffs, root)
            self.assertEqual(len(result.quotient), degree)
            self.assertAlmostEqual(result.remainder, poly_evaluate(coeffs, root), places=6)
            for probe in (-2, -1, 0, 1, 2):
                left = poly_evaluate(coeffs, probe)
                right = poly_evaluate(result.quotient, probe) * (probe - root) + result.remainder
                self.assertAlmostEqual(left, right, places=6)

if __name__ == "__main__":
    unittest.main()
