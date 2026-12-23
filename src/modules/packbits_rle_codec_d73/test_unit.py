import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(packbits_encode(b""), b"")
        self.assertEqual(packbits_encode(b"aaa"), bytes([254, 97]))
        self.assertEqual(packbits_encode(b"aa"), bytes([1, 97, 97]))
        self.assertEqual(packbits_encode(b"abc"), bytes([2, 97, 98, 99]))
        self.assertEqual(
            packbits_encode(b"aaabbbcccd"),
            bytes([254, 97, 254, 98, 254, 99, 0, 100]),
        )
        self.assertEqual(packbits_decode(bytes([254, 97, 254, 98, 254, 99, 0, 100])), b"aaabbbcccd")
        self.assertEqual(packbits_decode(bytes([128]) + packbits_encode(b"hello")), b"hello")
        stats = packbits_stats(packbits_encode(b"aaabcde"))
        self.assertEqual(stats.encoded_bytes, 7)
        self.assertEqual(stats.decoded_bytes, 7)
        self.assertEqual(stats.control_codes, 2)
        self.assertRaises(ValidationError, packbits_encode, "text")
        self.assertRaises(ValidationError, packbits_decode, 123)
        self.assertRaises(ValidationError, packbits_decode, bytes([3, 97, 98]))
        self.assertRaises(ValidationError, packbits_decode, bytes([255]))
        self.assertRaises(ValidationError, packbits_stats, "abc")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
