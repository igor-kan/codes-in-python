import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        sol = solve_linear_pp([[2.0, 1.0], [1.0, 3.0]], [5.0, 10.0])
        self.assertAlmostEqual(sol.x[0], 1.0, places=9)
        self.assertAlmostEqual(sol.x[1], 3.0, places=9)

if __name__ == "__main__":
    unittest.main()
