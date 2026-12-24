import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        r = bellman_ford(4, 0, [(0,1,4),(0,2,5),(2,1,-2),(1,3,1)])
        self.assertFalse(r.has_neg_cycle)
        self.assertEqual(r.distances[3], 4.0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
