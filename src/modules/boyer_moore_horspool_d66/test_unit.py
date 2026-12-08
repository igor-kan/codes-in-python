import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(horspool_search("abc", "abcabc").positions, [0, 3])
        self.assertEqual(horspool_search("aa", "aaaa").positions, [0, 1, 2])
        self.assertEqual(horspool_search("xyz", "abc").positions, [])
        self.assertEqual(horspool_search("", "ab").positions, [0, 1, 2])
        table = shift_table("abcabc")
        self.assertEqual(table["a"], 2)
        self.assertEqual(table["b"], 1)
        self.assertEqual(table["c"], 3)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
