import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7202)
        alphabet = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
        for _ in range(80):
            length = rng.randrange(0, 32)
            data = bytes(rng.randrange(256) for _ in range(length))
            encoded = base58_encode(data)
            self.assertEqual(base58_decode(encoded), data)
            self.assertEqual(base58_encode(base58_decode(encoded)), encoded)
            self.assertTrue(all(ch in alphabet for ch in encoded))
        self.assertEqual(base58_encode(b"\x00" * 5 + b"\xff"), "11111" + base58_encode(b"\xff"))

if __name__ == "__main__":
    unittest.main()
