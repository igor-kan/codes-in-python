import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6802)
        for _ in range(25):
            n = rng.randrange(2, 5)
            a = [[0.0] * n for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    if i != j:
                        a[i][j] = float(rng.randrange(-3, 4))
            for i in range(n):
                norm = sum(abs(a[i][j]) for j in range(n))
                a[i][i] = float(int(norm) + rng.randrange(1, 4))
            xstar = [float(rng.randrange(-5, 6)) for _ in range(n)]
            rhs = [sum(a[i][j] * xstar[j] for j in range(n)) for i in range(n)]
            result = sor_solve(a, rhs, 1.0, 1e-10, 4000)
            for i in range(n):
                self.assertAlmostEqual(result.solution[i], xstar[i], places=5)

if __name__ == "__main__":
    unittest.main()
