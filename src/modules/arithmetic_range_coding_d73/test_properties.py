import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7306)
        for _ in range(80):
            length = rng.randrange(0, 160)
            mode = rng.randrange(3)
            if mode == 0:
                data = bytes(rng.randrange(256) for _ in range(length))
            elif mode == 1:
                alphabet = [rng.randrange(256) for _ in range(rng.randrange(1, 5))]
                data = bytes(rng.choice(alphabet) for _ in range(length))
            else:
                value = rng.randrange(256)
                data = bytes([value]) * length
            encoded = arith_encode(data)
            self.assertEqual(arith_decode(encoded), data)
            stats = arith_stats(data)
            self.assertEqual(stats.input_bytes, length)
            self.assertEqual(stats.encoded_bytes, len(encoded))
            self.assertEqual(stats.distinct_bytes, len(set(data)))
            if length > 0:
                self.assertGreaterEqual(stats.encoded_bytes, 12)

if __name__ == "__main__":
    unittest.main()
