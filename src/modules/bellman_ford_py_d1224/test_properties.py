import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        bad = bellman_ford(3, 0, [(0,1,1),(1,2,-3),(2,0,1)])
        self.assertTrue(bad.has_neg_cycle)

if __name__ == "__main__":
    unittest.main()
