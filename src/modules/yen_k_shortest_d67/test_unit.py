import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        edges = [(0, 1, 1), (0, 2, 4), (1, 2, 2), (1, 3, 5), (2, 3, 1)]
        result = yen_k_shortest(4, edges, 0, 3, 3)
        self.assertEqual([p.cost for p in result], [4, 5, 6])
        self.assertEqual(result[0].path, [0, 1, 2, 3])
        self.assertEqual(yen_k_shortest(4, edges, 3, 0, 2), [])
        self.assertEqual(yen_k_shortest(4, edges, 0, 3, 1)[0].cost, 4)
        self.assertRaises(ValidationError, yen_k_shortest, 4, edges, 0, 3, 0)
        self.assertRaises(ValidationError, yen_k_shortest, 4, [(0, 1, -1)], 0, 1, 1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
