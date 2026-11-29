import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        tree = CritBitTree()
        sample = [b"", b"a", b"ab", b"abc", b"b", b"aa", b"\xff"]
        for key in sample:
            self.assertTrue(tree.insert(key))
        self.assertEqual(len(tree), len(sample))
        for key in sample:
            self.assertTrue(tree.contains(key))
        self.assertFalse(tree.insert(b"abc"))
        self.assertEqual(tree.keys(), sorted(set(sample)))
        self.assertTrue(tree.discard(b"ab"))
        self.assertFalse(tree.contains(b"ab"))
        self.assertFalse(tree.discard(b"missing"))
        self.assertEqual(len(tree), len(sample) - 1)
        self.assertEqual(tree.keys(), sorted(set(sample) - {b"ab"}))
        stats = tree.stats()
        self.assertEqual(stats.keys, len(tree))
        self.assertGreaterEqual(stats.nodes, 2 * len(tree) - 1)
        self.assertGreaterEqual(stats.depth, 1)
        self.assertIn(b"abc", tree)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
