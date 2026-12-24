import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        self.assertEqual(osa_distance("abc", "abc").distance, 0)
        self.assertEqual(osa_distance("ab", "ba").distance, osa_distance("ba", "ab").distance)

if __name__ == "__main__":
    unittest.main()
