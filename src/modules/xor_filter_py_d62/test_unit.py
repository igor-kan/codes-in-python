import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        keys = [b"alpha", b"bravo", b"charlie", b"delta", b"echo", b"foxtrot"]
        filt = XorFilter(keys)
        for key in keys:
            self.assertTrue(filt.contains(key))
        self.assertEqual(len(filt), len(keys))
        self.assertEqual(filt.stats().keys, len(keys))
        self.assertEqual(filt.stats().slots, 3 * filt._blocks)
        miss = sum(1 for i in range(400) if filt.contains(b"missing-" + str(i).encode()))
        self.assertLess(miss / 400.0, 0.20)
        twin = XorFilter(keys)
        self.assertEqual(twin._table, filt._table)
        self.assertEqual(twin.stats().seed, filt.stats().seed)
        with self.assertRaises(ValidationError):
            XorFilter([])
        with self.assertRaises(ValidationError):
            XorFilter(keys, fingerprint_bits=7)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
