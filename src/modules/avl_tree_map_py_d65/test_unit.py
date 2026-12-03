import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        tree = AVLMap()
        for key, value in [(5, 50), (3, 30), (7, 70), (2, 20), (4, 40), (6, 60), (8, 80)]:
            self.assertTrue(tree.put(key, value))
        self.assertFalse(tree.put(5, 55))
        self.assertEqual(tree.get(5), 55)
        self.assertEqual(tree.get(99), None)
        self.assertEqual(tree.keys(), [2, 3, 4, 5, 6, 7, 8])
        self.assertEqual(len(tree), 7)
        stats = tree.stats()
        self.assertEqual(stats.size, 7)
        self.assertGreaterEqual(stats.height, 3)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
