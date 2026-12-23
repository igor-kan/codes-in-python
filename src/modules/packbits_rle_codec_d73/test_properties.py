import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7302)
        for _ in range(100):
            length = rng.randrange(0, 300)
            buffer = bytearray()
            while len(buffer) < length:
                if rng.random() < 0.5:
                    value = rng.randrange(256)
                    buffer.extend([value] * rng.randrange(1, 140))
                else:
                    buffer.extend(rng.randrange(256) for _ in range(rng.randrange(1, 20)))
            data = bytes(buffer[:length])
            encoded = packbits_encode(data)
            self.assertEqual(packbits_decode(encoded), data)
            self.assertEqual(packbits_encode(packbits_decode(encoded)), encoded)
            stats = packbits_stats(encoded)
            self.assertEqual(stats.decoded_bytes, len(data))
            self.assertEqual(stats.encoded_bytes, len(encoded))
            self.assertGreaterEqual(stats.control_codes, 0)
        self.assertLess(len(packbits_encode(bytes([0]) * 500)), 20)

if __name__ == "__main__":
    unittest.main()
