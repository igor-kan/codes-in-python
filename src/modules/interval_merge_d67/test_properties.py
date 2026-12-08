import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6706)
        for _ in range(50):
            count = rng.randrange(0, 12)
            intervals = []
            for _ in range(count):
                start = rng.randrange(0, 30)
                end = rng.randrange(start, 31)
                intervals.append((start, end))
            result = merge_intervals(intervals)
            merged = result.intervals
            self.assertEqual(result.merged_count, len(intervals) - len(merged))
            self.assertEqual(union_measure(merged), union_measure(intervals))
            for left, right in zip(merged, merged[1:]):
                self.assertLess(left[1], right[0])
            for start, end in intervals:
                self.assertTrue(any(a <= start and end <= b for a, b in merged))

if __name__ == "__main__":
    unittest.main()
