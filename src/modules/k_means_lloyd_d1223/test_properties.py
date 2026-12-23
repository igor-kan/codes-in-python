import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        pts = [(0.0,), (1.0,), (10.0,), (11.0,)]
        cm = kmeans_lloyd(pts, 2)
        self.assertAlmostEqual(cm.inertia, 1.0, places=9)

if __name__ == "__main__":
    unittest.main()
