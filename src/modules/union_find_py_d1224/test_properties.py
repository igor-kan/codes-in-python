import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        d = DisjointSetPy(4)
        self.assertTrue(d.union(0, 1))
        self.assertFalse(d.union(0, 1))
        self.assertEqual(d.components, 3)

if __name__ == "__main__":
    unittest.main()
