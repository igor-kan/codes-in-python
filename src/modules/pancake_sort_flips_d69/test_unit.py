import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        r = pancake_sort([3, 6, 2, 8, 5])
        self.assertEqual(r.values, [2, 3, 5, 6, 8])
        self.assertTrue(all(2 <= f <= len(r.values) for f in r.flips))
        self.assertEqual(pancake_sort([7]).values, [7])
        self.assertEqual(pancake_sort([7]).flips, [])
        self.assertEqual(pancake_sort([1, 2, 3, 4]).flips, [])
        self.assertEqual(pancake_sort([4, 3, 2, 1]).values, [1, 2, 3, 4])
        self.assertEqual(pancake_sort([]).values, [])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
