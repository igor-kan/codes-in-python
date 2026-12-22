import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(roman_encode(1), "I")
        self.assertEqual(roman_encode(4), "IV")
        self.assertEqual(roman_encode(9), "IX")
        self.assertEqual(roman_encode(1994), "MCMXCIV")
        self.assertEqual(roman_encode(2024), "MMXXIV")
        self.assertEqual(roman_encode(3999), "MMMCMXCIX")
        self.assertEqual(roman_decode("MCMXCIV"), 1994)
        self.assertEqual(roman_decode("MMXXIV"), 2024)
        self.assertEqual(roman_decode("I"), 1)
        self.assertEqual(roman_roundtrip(49).symbols, 4)
        self.assertRaises(ValidationError, roman_encode, 0)
        self.assertRaises(ValidationError, roman_encode, 4000)
        self.assertRaises(ValidationError, roman_encode, True)
        self.assertRaises(ValidationError, roman_decode, "")
        self.assertRaises(ValidationError, roman_decode, "IIII")
        self.assertRaises(ValidationError, roman_decode, "ABC")
        self.assertRaises(ValidationError, roman_decode, "IVI")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
