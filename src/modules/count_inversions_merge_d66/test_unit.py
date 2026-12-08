import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(count_inversions([2, 4, 1, 3, 5]).count, 3)
        self.assertEqual(count_inversions([1, 2, 3, 4]).count, 0)
        self.assertEqual(count_inversions([3, 2, 1]).count, 3)
        self.assertEqual(count_inversions([2, 2, 1]).count, 2)
        result = count_inversions([5, 1, 4, 2, 3])
        self.assertEqual(result.count, 6)
        self.assertEqual(result.sorted_values, [1, 2, 3, 4, 5])
        self.assertEqual(count_inversions([]).sorted_values, [])
        self.assertEqual(inversion_count([2, 1]), 1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
