import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        tree = BTree(2)
        for value in [10, 20, 5, 6, 12, 30, 7, 17]:
            self.assertTrue(tree.insert(value))
        self.assertFalse(tree.insert(10))
        self.assertEqual(len(tree), 8)
        self.assertEqual(tree.to_list(), [5, 6, 7, 10, 12, 17, 20, 30])
        for value in [5, 6, 7, 10, 12, 17, 20, 30]:
            self.assertTrue(tree.search(value))
        self.assertFalse(tree.search(999))
        self.assertGreaterEqual(tree.height(), 1)
        self.assertEqual(tree.stats().size, 8)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
