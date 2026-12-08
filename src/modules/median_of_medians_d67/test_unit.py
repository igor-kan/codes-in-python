import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        data = [3, 1, 4, 1, 5, 9, 2, 6]
        self.assertEqual(median_of_medians_kth(data, 0).value, 1)
        self.assertEqual(median_of_medians_kth(data, 3).value, 3)
        self.assertEqual(median_of_medians_kth(data, 4).value, 4)
        self.assertEqual(median_of_medians_kth(data, 7).value, 9)
        self.assertEqual(median_of_medians_kth([7], 0).value, 7)
        self.assertEqual(median_of_medians_kth([2, 2, 2], 2).value, 2)
        self.assertRaises(ValidationError, median_of_medians_kth, data, -1)
        self.assertRaises(ValidationError, median_of_medians_kth, data, 8)
        self.assertRaises(ValidationError, median_of_medians_kth, [], 0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
