import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        triangle = [(0, 1), (1, 2), (2, 0)]
        self.assertEqual(karger_min_cut(3, triangle, trials=300, seed=11).cut, 2)
        square = [(0, 1), (1, 2), (2, 3), (3, 0)]
        self.assertEqual(karger_min_cut(4, square, trials=300, seed=12).cut, 2)
        bridged = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3)]
        self.assertEqual(karger_min_cut(6, bridged, trials=400, seed=13).cut, 1)
        self.assertEqual(karger_min_cut(1, [], trials=5, seed=1).cut, 0)
        self.assertRaises(ValidationError, karger_min_cut, 0, [])
        self.assertRaises(ValidationError, karger_min_cut, 3, triangle, 0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
