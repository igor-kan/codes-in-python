import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7207)
        for _ in range(80):
            count = rng.randrange(0, 12)
            intervals = []
            for _ in range(count):
                start = rng.randrange(-5, 10)
                end = start + rng.randrange(1, 6)
                intervals.append((start, end))
            summary = max_interval_overlap(intervals)
            if not intervals:
                expected = 0
            else:
                expected = max(
                    sum(1 for a, b in intervals if a <= point < b)
                    for point, _ in intervals
                )
            self.assertEqual(summary.max_overlap, expected)
            if summary.max_overlap == 0:
                self.assertIsNone(summary.peak_coordinate)
            else:
                self.assertIsNotNone(summary.peak_coordinate)
                point = summary.peak_coordinate
                active = sum(1 for a, b in intervals if a <= point < b)
                self.assertEqual(active, summary.max_overlap)

if __name__ == "__main__":
    unittest.main()
