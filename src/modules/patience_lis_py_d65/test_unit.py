import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(lis_length([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(lis_sequence([10, 9, 2, 5, 3, 7, 101, 18]), [2, 3, 7, 18])
        self.assertEqual(lis_length([]), 0)
        self.assertEqual(lis_sequence([]), [])
        self.assertEqual(lis_length([3, 3, 3]), 1)
        self.assertEqual(lis_sequence([1, 2, 3, 4]), [1, 2, 3, 4])
        self.assertEqual(lis_result([5, 1, 4, 2, 3]).length, 3)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
