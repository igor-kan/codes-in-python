import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        h = convex_hull([(0,0),(4,0),(4,4),(0,4),(2,2),(2,0)])
        self.assertEqual(len(h.vertices), 4)
        self.assertEqual(h.area2x, 32)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
