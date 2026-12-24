import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        r = dijkstra_route(4, 0, 3, [(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5)])
        self.assertEqual(r.distance, 4.0)
        self.assertEqual(r.path, (0, 2, 1, 3))
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
