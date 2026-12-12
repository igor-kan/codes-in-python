import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7003)
        for _ in range(80):
            n = rng.randrange(1, 6)
            piles = [rng.randrange(0, 16) for _ in range(n)]
            res = analyze_nim(piles)
            if res.winning:
                self.assertGreaterEqual(res.move_pile, 0)
                self.assertGreater(res.move_take, 0)
                self.assertLessEqual(res.move_take, piles[res.move_pile])
                follow = analyze_nim(apply_move(piles, res.move_pile, res.move_take))
                self.assertEqual(follow.nim_sum, 0)
                self.assertFalse(follow.winning)
            else:
                self.assertEqual(res.nim_sum, 0)
                self.assertEqual(res.move_pile, -1)

if __name__ == "__main__":
    unittest.main()
