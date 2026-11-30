import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        bits = [1, 0, 1, 1, 0, 1, 0, 0]
        bv = SuccinctBitVector(bits)
        self.assertEqual(len(bv), 8)
        self.assertEqual(bv.count(), 4)
        self.assertEqual([bv.access(i) for i in range(8)], bits)
        self.assertEqual([bv[i] for i in range(8)], bits)
        self.assertEqual(bv.rank1(0), 0)
        self.assertEqual(bv.rank1(1), 1)
        self.assertEqual(bv.rank1(4), 3)
        self.assertEqual(bv.rank1(8), 4)
        self.assertEqual(bv.rank0(8), 4)
        self.assertEqual([bv.select1(k) for k in range(4)], [0, 2, 3, 5])
        self.assertEqual([bv.select0(k) for k in range(4)], [1, 4, 6, 7])
        self.assertRaises(ValidationError, SuccinctBitVector, [0, 2, 1])
        self.assertRaises(ValidationError, bv.access, 8)
        self.assertRaises(ValidationError, bv.rank1, 9)
        self.assertRaises(ValidationError, bv.rank1, -1)
        self.assertRaises(ValidationError, bv.select1, 4)
        self.assertRaises(ValidationError, bv.select0, 4)
        stats = bv.stats()
        self.assertEqual(stats.length, 8)
        self.assertEqual(stats.ones, 4)
        self.assertEqual(stats.words, 1)
        wide = SuccinctBitVector([1 if i % 3 == 0 else 0 for i in range(130)])
        self.assertEqual(wide.rank1(130), wide.count())
        for pos in range(130):
            self.assertEqual(wide.access(pos), 1 if pos % 3 == 0 else 0)
            self.assertEqual(wide.rank1(pos) + wide.rank0(pos), pos)
        for k in range(wide.count()):
            pos = wide.select1(k)
            self.assertEqual(wide.rank1(pos + 1), k + 1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
