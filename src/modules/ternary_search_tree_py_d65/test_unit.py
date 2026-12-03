import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        tst = TernarySearchTree()
        for word in ["cat", "car", "cart", "dog", "do", "cap"]:
            self.assertTrue(tst.insert(word))
        self.assertFalse(tst.insert("car"))
        self.assertEqual(len(tst), 6)
        self.assertTrue(tst.contains("cart"))
        self.assertFalse(tst.contains("ca"))
        self.assertFalse(tst.contains("carts"))
        self.assertEqual(tst.keys(), ["cap", "car", "cart", "cat", "do", "dog"])
        self.assertEqual(tst.keys("car"), ["car", "cart"])
        self.assertEqual(tst.keys("do"), ["do", "dog"])
        self.assertRaises(ValidationError, tst.insert, "")
        self.assertEqual(tst.stats().words, 6)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
