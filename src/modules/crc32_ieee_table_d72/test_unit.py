import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        result = crc32_checksum(b"123456789")
        self.assertEqual(result.checksum, 0xCBF43926)
        self.assertEqual(result.hex_digest, "cbf43926")
        self.assertEqual(crc32_checksum(b"").checksum, 0)
        self.assertEqual(crc32_checksum(b"").hex_digest, "00000000")
        self.assertEqual(crc32_checksum(b"hello").hex_digest, "3610a686")
        self.assertEqual(crc32_checksum(bytearray(b"123456789")).checksum, 0xCBF43926)
        self.assertRaises(ValidationError, crc32_checksum, "text")
        self.assertRaises(ValidationError, crc32_checksum, 123)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
