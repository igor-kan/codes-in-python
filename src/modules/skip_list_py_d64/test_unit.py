import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        sl = SkipList(7)
        self.assertIsNone(sl.get(1))
        self.assertTrue(sl.put(1, 10))
        self.assertFalse(sl.put(1, 11))
        self.assertEqual(sl.get(1), 11)
        for k in [5, 3, 9, 7]:
            self.assertTrue(sl.put(k, k * 2))
        self.assertEqual(len(sl), 5)
        self.assertEqual(sl.items(), [(1, 11), (3, 6), (5, 10), (7, 14), (9, 18)])
        self.assertTrue(sl.remove(5))
        self.assertFalse(sl.remove(5))
        self.assertEqual(len(sl), 4)
        self.assertIsNone(sl.get(5))
        self.assertEqual(sl.stats().size, 4)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
