import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        import zlib
        rng = random.Random(7201)
        for _ in range(80):
            length = rng.randrange(0, 200)
            data = bytes(rng.randrange(256) for _ in range(length))
            result = crc32_checksum(data)
            self.assertEqual(result.checksum, zlib.crc32(data) & 0xFFFFFFFF)
            self.assertEqual(result.hex_digest, f"{result.checksum:08x}")
            self.assertEqual(len(result.hex_digest), 8)

if __name__ == "__main__":
    unittest.main()
