import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(bitap_search("abc", "abcabc").positions, (0, 3))
        self.assertEqual(bitap_search("aa", "aaaa").positions, (0, 1, 2))
        self.assertEqual(bitap_search("a", "banana").positions, (1, 3, 5))
        self.assertEqual(bitap_search("xyz", "abc").positions, ())
        result = bitap_search("aba", "ababa")
        self.assertEqual(result.positions, (0, 2))
        self.assertEqual(result.pattern_length, 3)
        self.assertEqual(result.text_length, 5)
        self.assertEqual(bitap_search("longer", "sh").positions, ())
        self.assertRaises(ValidationError, bitap_search, "", "abc")
        self.assertRaises(ValidationError, bitap_search, "a", 123)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
