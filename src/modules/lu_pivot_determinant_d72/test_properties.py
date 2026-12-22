import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import itertools
        import random
        rng = random.Random(7205)

        def exact_det(mat):
            size = len(mat)
            total = 0
            for perm in itertools.permutations(range(size)):
                inversions = sum(
                    1
                    for i in range(size)
                    for j in range(i + 1, size)
                    if perm[i] > perm[j]
                )
                product = 1
                for i in range(size):
                    product *= mat[i][perm[i]]
                total += -product if inversions % 2 else product
            return total

        for _ in range(40):
            size = rng.randrange(1, 5)
            mat = [[rng.randrange(-4, 5) for _ in range(size)] for _ in range(size)]
            expected = float(exact_det(mat))
            self.assertAlmostEqual(lu_determinant(mat), expected, places=6)
            if abs(expected) > 1e-9:
                rhs = [rng.randrange(-5, 6) for _ in range(size)]
                solution = lu_solve(mat, rhs)
                for i in range(size):
                    residual = sum(mat[i][j] * solution[j] for j in range(size)) - rhs[i]
                    self.assertAlmostEqual(residual, 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
