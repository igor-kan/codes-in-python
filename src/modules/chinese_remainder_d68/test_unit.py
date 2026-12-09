import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        result = chinese_remainder([2, 3, 2], [3, 5, 7])
        self.assertTrue(result.consistent)
        self.assertEqual(result.value, 23)
        self.assertEqual(result.modulus, 105)
        single = chinese_remainder([5], [7])
        self.assertEqual(single.value, 5)
        self.assertEqual(single.modulus, 7)
        clash = chinese_remainder([1, 2], [2, 4])
        self.assertFalse(clash.consistent)
        self.assertRaises(ValidationError, chinese_remainder, [1], [2, 3])
        self.assertRaises(ValidationError, chinese_remainder, [], [])
        self.assertRaises(ValidationError, chinese_remainder, [1], [0])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
