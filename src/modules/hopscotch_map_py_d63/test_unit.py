import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        m = HopscotchMap(16)
        self.assertEqual(len(m), 0)
        for i in range(200):
            self.assertTrue(m.put(i, i * 3))
        self.assertEqual(len(m), 200)
        for i in range(200):
            self.assertEqual(m.get(i), i * 3)
        self.assertIsNone(m.get(999))
        self.assertRaises(ValidationError, m.put, -1, 0)
        self.assertRaises(ValidationError, m.put, "x", 0)
        self.assertTrue(m.put(0, 77))
        self.assertEqual(m.get(0), 77)
        self.assertEqual(len(m), 200)
        self.assertTrue(m.remove(0))
        self.assertFalse(m.remove(0))
        self.assertIsNone(m.get(0))
        self.assertEqual(len(m), 199)
        stats = m.stats()
        self.assertEqual(stats.capacity, m._cap)
        self.assertEqual(stats.size, len(m))
        self.assertLessEqual(stats.load, 0.75)
        self.assertEqual(sorted(m.keys()), sorted(i for i in range(200) if i != 0))
        for idx, bits in enumerate(m._hops):
            self.assertLess(bits, 1 << 8)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
