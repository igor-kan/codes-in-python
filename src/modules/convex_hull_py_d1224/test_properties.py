import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        h = convex_hull([(0,0),(1,0),(3,0),(0,3),(1,1)])
        self.assertEqual(len(h.vertices), 3)
        self.assertEqual(h.area2x, 9)

if __name__ == "__main__":
    unittest.main()
