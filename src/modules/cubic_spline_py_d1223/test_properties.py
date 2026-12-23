import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        xs = [0.0, 1.0, 2.0, 3.0]
        ys = [0.0, 1.0, 4.0, 9.0]
        sp = fit_natural_spline(xs, ys)
        for x, y in zip(xs, ys):
            self.assertAlmostEqual(eval_spline(sp, x), y, places=9)

if __name__ == "__main__":
    unittest.main()
