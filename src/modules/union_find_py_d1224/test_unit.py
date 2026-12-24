import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        d = DisjointSetPy(5)
        self.assertTrue(d.union(0, 1))
        self.assertTrue(d.union(1, 2))
        self.assertEqual(d.components, 3)
        self.assertEqual(d.size[d.find(0)], 3)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
