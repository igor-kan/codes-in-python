import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        self.assertIsNone(crt_solve([Congruence(1, 4), Congruence(2, 6)]))
        res = crt_solve([Congruence(2, 4), Congruence(4, 6)])
        self.assertEqual(res, Congruence(10, 12))

if __name__ == "__main__":
    unittest.main()
