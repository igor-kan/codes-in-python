import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(base58_encode(b""), "")
        self.assertEqual(base58_encode(b"\x00"), "1")
        self.assertEqual(base58_encode(b"\x01"), "2")
        self.assertEqual(base58_encode(b"\x39"), "z")
        self.assertEqual(base58_encode(b"\x3a"), "21")
        self.assertEqual(base58_encode(b"\x00\x01"), "12")
        self.assertEqual(base58_encode(b"Hello World"), "JxF12TrwUP45BMd")
        self.assertEqual(base58_decode(""), b"")
        self.assertEqual(base58_decode("1"), b"\x00")
        self.assertEqual(base58_decode("2"), b"\x01")
        self.assertEqual(base58_decode("21"), b"\x3a")
        self.assertEqual(base58_decode("JxF12TrwUP45BMd"), b"Hello World")
        stats = base58_stats("1112")
        self.assertEqual(stats.characters, 4)
        self.assertEqual(stats.leading_zeros, 3)
        self.assertRaises(ValidationError, base58_decode, "0OIl")
        self.assertRaises(ValidationError, base58_encode, "text")
        self.assertRaises(ValidationError, base58_stats, "abc0")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
