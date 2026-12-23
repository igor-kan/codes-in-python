import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        rv = pagerank_solve(4, [(0, 1), (2, 1), (3, 1)])
        self.assertAlmostEqual(sum(rv.scores), 1.0, places=9)
        self.assertGreater(rv.scores[1], rv.scores[0])

if __name__ == "__main__":
    unittest.main()
