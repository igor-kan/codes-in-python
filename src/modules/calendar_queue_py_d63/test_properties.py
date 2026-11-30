import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import heapq
        import random
        rng = random.Random(777)
        q = CalendarQueue(8)
        reference: List[Tuple[int, int, int]] = []
        seq = 0
        for _ in range(600):
            if rng.randrange(0, 4) != 0 or not reference:
                stamp = rng.randrange(0, 500)
                item = rng.randrange(0, 1000)
                q.add(stamp, item)
                heapq.heappush(reference, (stamp, seq, item))
                seq += 1
            else:
                got = q.pop()
                want_stamp, _, want_item = heapq.heappop(reference)
                self.assertIsNotNone(got)
                self.assertEqual(got, (want_stamp, want_item))
            self.assertEqual(len(q), len(reference))
        while reference:
            want_stamp, _, want_item = heapq.heappop(reference)
            self.assertEqual(q.pop(), (want_stamp, want_item))
        self.assertEqual(len(q), 0)
        self.assertGreaterEqual(q.stats().width, 1)

if __name__ == "__main__":
    unittest.main()
