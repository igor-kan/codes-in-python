import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        matrix = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16]]
        hit = saddleback_search(matrix, 5)
        self.assertTrue(hit.found)
        self.assertEqual((hit.row, hit.col), (1, 1))
        self.assertEqual(hit.probes, 4)
        corner = saddleback_search(matrix, 1)
        self.assertTrue(corner.found)
        self.assertEqual((corner.row, corner.col), (0, 0))
        bottom = saddleback_search(matrix, 16)
        self.assertEqual((bottom.row, bottom.col), (2, 3))
        self.assertEqual(bottom.probes, 3)
        miss = saddleback_search(matrix, 15)
        self.assertFalse(miss.found)
        self.assertEqual((miss.row, miss.col), (-1, -1))
        single = saddleback_search([[42]], 42)
        self.assertEqual((single.found, single.row, single.col), (True, 0, 0))
        self.assertFalse(saddleback_search([[42]], 41).found)
        self.assertRaises(ValidationError, saddleback_search, [], 1)
        self.assertRaises(ValidationError, saddleback_search, [[]], 1)
        self.assertRaises(ValidationError, saddleback_search, [[1, 2], [3]], 2)
        self.assertRaises(ValidationError, saddleback_search, [[1, "x"]], 1)
        self.assertRaises(ValidationError, saddleback_search, [[1]], True)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
