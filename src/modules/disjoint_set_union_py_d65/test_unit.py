import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        ds = DisjointSet(6)
        self.assertEqual(ds.stats().components, 6)
        self.assertTrue(ds.union(0, 1))
        self.assertTrue(ds.union(2, 3))
        self.assertFalse(ds.union(1, 0))
        self.assertTrue(ds.union(1, 3))
        self.assertTrue(ds.connected(0, 3))
        self.assertFalse(ds.connected(0, 4))
        self.assertEqual(ds.groups(), [[0, 1, 2, 3], [4], [5]])
        self.assertEqual(ds.stats().components, 3)
        self.assertRaises(ValidationError, ds.find, 9)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
