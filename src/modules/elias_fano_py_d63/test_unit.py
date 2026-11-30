import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        values = [3, 4, 7, 13, 14, 15, 21, 25]
        ef = EliasFano(values)
        self.assertEqual(len(ef), len(values))
        for idx, value in enumerate(values):
            self.assertEqual(ef[idx], value)
            self.assertEqual(ef.select(idx), value)
        self.assertEqual(ef.rank_le(0), 0)
        self.assertEqual(ef.rank_le(2), 0)
        self.assertEqual(ef.rank_le(3), 1)
        self.assertEqual(ef.rank_le(12), 3)
        self.assertEqual(ef.rank_le(25), 8)
        self.assertEqual(ef.rank_le(100), 8)
        self.assertEqual(ef.predecessor(13), 13)
        self.assertEqual(ef.predecessor(12), 7)
        self.assertIsNone(ef.predecessor(2))
        self.assertEqual(ef.successor(5), 7)
        self.assertEqual(ef.successor(13), 13)
        self.assertIsNone(ef.successor(26))
        self.assertIn(14, ef)
        self.assertNotIn(12, ef)
        self.assertRaises(ValidationError, EliasFano, [3, 2, 1])
        self.assertRaises(ValidationError, EliasFano, [-1, 2])
        self.assertRaises(ValidationError, EliasFano, [1.5])
        self.assertRaises(ValidationError, ef.__getitem__, 8)
        empty = EliasFano([])
        self.assertEqual(len(empty), 0)
        self.assertIsNone(empty.predecessor(10))
        self.assertIsNone(empty.successor(0))
        self.assertEqual(empty.rank_le(5), 0)
        stats = ef.stats()
        self.assertEqual(stats.length, len(values))
        self.assertGreaterEqual(stats.low_bits, 1)
        self.assertGreater(stats.bits, len(values))
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
