import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(arith_decode(arith_encode(b"")), b"")
        self.assertEqual(arith_decode(arith_encode(b"A")), b"A")
        self.assertEqual(arith_decode(arith_encode(b"ABRACADABRA")), b"ABRACADABRA")
        self.assertEqual(arith_decode(arith_encode(bytes(range(256)))), bytes(range(256)))
        encoded = arith_encode(b"ABRACADABRA")
        self.assertEqual(encoded[:2], bytes([0, 6]))
        stats = arith_stats(b"ABRACADABRA")
        self.assertEqual(stats.input_bytes, 11)
        self.assertEqual(stats.encoded_bytes, len(encoded))
        self.assertEqual(stats.distinct_bytes, 5)
        repeated = arith_encode(bytes([122]) * 200)
        self.assertEqual(arith_decode(repeated), bytes([122]) * 200)
        self.assertLess(len(repeated), 200)
        self.assertRaises(ValidationError, arith_encode, "text")
        self.assertRaises(ValidationError, arith_decode, 123)
        self.assertRaises(ValidationError, arith_decode, b"")
        self.assertRaises(ValidationError, arith_decode, bytes([0]) * 6)
        self.assertRaises(ValidationError, arith_decode, bytes([0, 1, 0, 0, 0, 0]))
        self.assertRaises(ValidationError, arith_stats, "text")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
