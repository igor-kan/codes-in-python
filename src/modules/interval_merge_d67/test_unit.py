import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        merged = merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)])
        self.assertEqual(merged.intervals, [(1, 6), (8, 10), (15, 18)])
        self.assertEqual(merged.merged_count, 1)
        nested = merge_intervals([(1, 10), (2, 3), (4, 5)])
        self.assertEqual(nested.intervals, [(1, 10)])
        self.assertEqual(nested.merged_count, 2)
        self.assertEqual(merge_intervals([]).intervals, [])
        self.assertEqual(merge_intervals([(1, 2), (2, 3)]).intervals, [(1, 3)])
        self.assertRaises(ValidationError, merge_intervals, [(5, 2)])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
