import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import bisect
        import random
        rng = random.Random(9090)
        for _ in range(30):
            length = rng.randrange(0, 80)
            values = []
            current = 0
            for _ in range(length):
                current += rng.randrange(0, 9)
                values.append(current)
            efs = EliasFano(values)
            self.assertEqual(len(efs), len(values))
            for idx, value in enumerate(values):
                self.assertEqual(efs[idx], value)
            stats = efs.stats()
            self.assertLessEqual(stats.bits, len(values) * (stats.low_bits + 2) + (values[-1] if values else 0) + 2)
            for _ in range(40):
                probe = rng.randrange(0, (values[-1] if values else 10) + 20)
                expected = bisect.bisect_right(values, probe)
                self.assertEqual(efs.rank_le(probe), expected)
                if expected == 0:
                    self.assertIsNone(efs.predecessor(probe))
                else:
                    self.assertEqual(efs.predecessor(probe), values[expected - 1])
                pos = bisect.bisect_left(values, probe)
                if pos >= len(values):
                    self.assertIsNone(efs.successor(probe))
                else:
                    self.assertEqual(efs.successor(probe), values[pos])
                self.assertEqual(probe in efs, probe in values)
            if values:
                for idx in (0, len(values) // 2, len(values) - 1):
                    self.assertEqual(efs.select(idx), values[idx])

if __name__ == "__main__":
    unittest.main()
