import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(verhoeff_check_digit("2363"), 4)
        self.assertEqual(verhoeff_check_digit("12345"), 1)
        self.assertEqual(verhoeff_check_digit("75872"), 2)
        self.assertEqual(verhoeff_check_digit("142857"), 0)
        good = verhoeff_validate("23634")
        self.assertTrue(good.valid)
        self.assertEqual(good.expected_check_digit, 4)
        self.assertEqual(good.length, 5)
        bad = verhoeff_validate("23635")
        self.assertFalse(bad.valid)
        self.assertEqual(bad.expected_check_digit, 4)
        self.assertRaises(ValidationError, verhoeff_check_digit, "")
        self.assertRaises(ValidationError, verhoeff_check_digit, "9x")
        self.assertRaises(ValidationError, verhoeff_validate, "9")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
