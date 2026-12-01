import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(build_lps("ABABCABAB"), [0, 0, 1, 2, 0, 1, 2, 3, 4])
        self.assertEqual(kmp_search("ABABDABACDABABCABAB", "ABABCABAB"), [10])
        self.assertEqual(kmp_search("aaaaa", "aa"), [0, 1, 2, 3])
        self.assertEqual(kmp_search("abc", ""), [])
        self.assertFalse(kmp_contains("abc", "d"))
        self.assertTrue(kmp_contains("abcabc", "cab"))
        self.assertEqual(kmp_stats("abcabc", "abc").matches, 2)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
