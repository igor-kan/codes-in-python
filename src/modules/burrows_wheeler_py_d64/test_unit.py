import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        text = "banana$"
        transformed, primary = bwt_transform(text)
        self.assertEqual(len(transformed), len(text))
        self.assertEqual(bwt_inverse(transformed, primary), text)
        empty_t, empty_p = bwt_transform("")
        self.assertEqual(empty_t, "")
        self.assertEqual(bwt_inverse(empty_t, empty_p), "")
        self.assertRaises(ValidationError, bwt_inverse, "abc", 5)
        self.assertEqual(bwt_stats(text).length, len(text))
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
