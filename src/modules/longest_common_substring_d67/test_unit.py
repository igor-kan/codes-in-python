import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        result = longest_common_substring("abcde", "cdef")
        self.assertEqual(result.length, 3)
        self.assertEqual(result.text, "cde")
        self.assertEqual(longest_common_substring("aaaa", "aa").length, 2)
        self.assertEqual(longest_common_substring("abc", "xyz").length, 0)
        self.assertEqual(longest_common_substring("", "abc").text, "")
        self.assertEqual(longest_common_substring("banana", "ananas").text, "anana")
        self.assertEqual(longest_common_substring("banana", "ananas").length, 5)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
