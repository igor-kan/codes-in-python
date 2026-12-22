import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        summary = max_interval_overlap([(0, 5), (1, 3), (2, 6)])
        self.assertEqual(summary.max_overlap, 3)
        self.assertEqual(summary.peak_coordinate, 2.0)
        self.assertEqual(max_interval_overlap([(0, 1), (1, 2)]).max_overlap, 1)
        nested = max_interval_overlap([(0, 10), (2, 4), (3, 5)])
        self.assertEqual(nested.max_overlap, 3)
        self.assertEqual(nested.peak_coordinate, 3.0)
        self.assertEqual(max_interval_overlap([(0.0, 2.5)]).max_overlap, 1)
        empty = max_interval_overlap([])
        self.assertEqual(empty.max_overlap, 0)
        self.assertIsNone(empty.peak_coordinate)
        self.assertRaises(ValidationError, max_interval_overlap, [(1, 1)])
        self.assertRaises(ValidationError, max_interval_overlap, [(2, 1)])
        self.assertRaises(ValidationError, max_interval_overlap, [(0, float("inf"))])
        self.assertRaises(ValidationError, max_interval_overlap, [(0, 1, 2)])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
