import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(31337)
        for _ in range(20):
            bits = [rng.randrange(0, 2) for _ in range(257)]
            bv = SuccinctBitVector(bits)
            self.assertEqual(len(bv), len(bits))
            self.assertEqual(bv.count(), sum(bits))
            running = 0
            for pos in range(len(bits) + 1):
                if pos > 0:
                    running += bits[pos - 1]
                self.assertEqual(bv.rank1(pos), running)
                self.assertEqual(bv.rank0(pos), pos - running)
            for k in range(bv.count()):
                pos = bv.select1(k)
                self.assertEqual(bits[pos], 1)
                self.assertEqual(bv.rank1(pos + 1), k + 1)
            zeros = len(bits) - bv.count()
            for k in range(zeros):
                pos = bv.select0(k)
                self.assertEqual(bits[pos], 0)
                self.assertEqual(bv.rank0(pos + 1), k + 1)
            for pos in (0, len(bits) // 2, len(bits) - 1):
                self.assertEqual(bv.access(pos), bits[pos])
            self.assertEqual(bv.stats().words, (len(bits) + 63) // 64)

if __name__ == "__main__":
    unittest.main()
