import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        result = prim_mst(4, [(0, 1, 1), (0, 2, 4), (1, 2, 2), (1, 3, 5), (2, 3, 3)])
        self.assertEqual(result.total_weight, 6)
        self.assertEqual(len(result.edges), 3)
        self.assertTrue(result.connected)
        self.assertEqual(sorted(weight for _, _, weight in result.edges), [1, 2, 3])
        forest = prim_mst(4, [(0, 1, 2), (2, 3, 4)])
        self.assertEqual(forest.total_weight, 6)
        self.assertEqual(len(forest.edges), 2)
        self.assertFalse(forest.connected)
        isolated = prim_mst(3, [(0, 1, 5)])
        self.assertEqual(isolated.total_weight, 5)
        self.assertEqual(len(isolated.edges), 1)
        self.assertFalse(isolated.connected)
        single = prim_mst(1, [])
        self.assertEqual(single.total_weight, 0)
        self.assertEqual(single.edges, ())
        self.assertTrue(single.connected)
        negative = prim_mst(3, [(0, 1, -2), (1, 2, -3), (0, 2, 10)])
        self.assertEqual(negative.total_weight, -5)
        self.assertTrue(negative.connected)
        self.assertRaises(ValidationError, prim_mst, 0, [])
        self.assertRaises(ValidationError, prim_mst, True, [])
        self.assertRaises(ValidationError, prim_mst, 2, [(0, 1)])
        self.assertRaises(ValidationError, prim_mst, 2, [(0, 2, 1)])
        self.assertRaises(ValidationError, prim_mst, 2, [(False, 1, 1)])
        self.assertRaises(ValidationError, prim_mst, 2, [(0, 1, 1.5)])
        self.assertRaises(ValidationError, prim_mst, 2, "edges")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
