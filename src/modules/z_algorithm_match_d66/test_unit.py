import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(z_search("ab", "ababab").positions, [0, 2, 4])
        self.assertEqual(z_search("ab", "ababab").matches, 3)
        self.assertEqual(z_search("a", "aaa").positions, [0, 1, 2])
        self.assertEqual(z_search("abc", "ab").positions, [])
        self.assertEqual(z_search("", "ab").positions, [0, 1, 2])
        text = "aaaa"
        z = z_values(text)
        self.assertEqual(z[0], 0)
        self.assertEqual(z[1:], [3, 2, 1])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
