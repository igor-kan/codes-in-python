import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        res = hungarian_solve([[4, 1, 3], [2, 0, 5], [3, 2, 2]])
        self.assertEqual(sorted(res.assignment), [0, 1, 2])
        self.assertEqual(res.min_cost, 5)

if __name__ == "__main__":
    unittest.main()
