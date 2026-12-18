import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(luhn_check_digit("7992739871"), 3)
        self.assertEqual(luhn_check_digit("0"), 0)
        good = luhn_validate("79927398713")
        self.assertTrue(good.valid)
        self.assertEqual(good.expected_check_digit, 3)
        self.assertEqual(good.length, 11)
        bad = luhn_validate("79927398714")
        self.assertFalse(bad.valid)
        self.assertEqual(bad.expected_check_digit, 3)
        self.assertFalse(luhn_validate("79927398710").valid)
        self.assertRaises(ValidationError, luhn_check_digit, "")
        self.assertRaises(ValidationError, luhn_check_digit, "12a")
        self.assertRaises(ValidationError, luhn_validate, "7")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
