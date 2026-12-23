import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        r = newton_poly_root([1.0, -6.0, 11.0, -6.0], 2.9)
        self.assertAlmostEqual(r.x, 3.0, places=9)

if __name__ == "__main__":
    unittest.main()
