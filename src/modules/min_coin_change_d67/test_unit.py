import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        result = min_coin_change([1, 2, 5], 11)
        self.assertEqual(result.coins, 3)
        self.assertEqual(sum(result.combination), 11)
        self.assertEqual(result.combination, sorted(result.combination))
        empty = min_coin_change([1, 2, 5], 0)
        self.assertEqual(empty.coins, 0)
        self.assertEqual(empty.combination, [])
        self.assertEqual(min_coin_change([2], 3).coins, -1)
        self.assertEqual(min_coin_change([3, 7], 5).coins, -1)
        self.assertRaises(ValidationError, min_coin_change, [1], -1)
        self.assertRaises(ValidationError, min_coin_change, [0, 1], 5)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
