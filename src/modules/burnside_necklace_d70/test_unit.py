import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(count_necklaces(3, 2), 4)
        self.assertEqual(count_necklaces(4, 2), 6)
        self.assertEqual(count_necklaces(6, 3), 130)
        self.assertEqual(count_bracelets(3, 2), 4)
        self.assertEqual(count_bracelets(4, 2), 6)
        summary = necklace_summary(4, 2)
        self.assertEqual(summary.necklaces, 6)
        self.assertEqual(summary.bracelets, 6)
        self.assertEqual(summary.size, 4)
        self.assertEqual(summary.colors, 2)
        self.assertRaises(ValidationError, count_necklaces, 0, 2)
        self.assertRaises(ValidationError, count_necklaces, 3, 0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
