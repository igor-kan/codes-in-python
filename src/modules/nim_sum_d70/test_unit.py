import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        balanced = analyze_nim([1, 2, 3])
        self.assertEqual(balanced.nim_sum, 0)
        self.assertFalse(balanced.winning)
        winning = analyze_nim([3, 4, 5])
        self.assertTrue(winning.winning)
        self.assertGreaterEqual(winning.move_pile, 0)
        after = apply_move([3, 4, 5], winning.move_pile, winning.move_take)
        self.assertEqual(analyze_nim(after).nim_sum, 0)
        self.assertEqual(sum(after), sum([3, 4, 5]) - winning.move_take)
        self.assertRaises(ValidationError, analyze_nim, [])
        self.assertRaises(ValidationError, analyze_nim, [-1, 2])
        self.assertRaises(ValidationError, apply_move, [1, 2], 5, 1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
