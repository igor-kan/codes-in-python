import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6904)
        square = [(0, 0), (5, 0), (5, 5), (0, 5)]
        for _ in range(50):
            px = rng.uniform(-6, 11)
            py = rng.uniform(-6, 11)
            base = winding_number((px, py), square)
            self.assertEqual(base.inside, base.winding != 0)
            k = rng.randrange(0, 4)
            rotated = square[k:] + square[:k]
            self.assertEqual(winding_number((px, py), rotated).winding, base.winding)
            tx = rng.randrange(-5, 6)
            ty = rng.randrange(-5, 6)
            moved = [(x + tx, y + ty) for x, y in square]
            self.assertEqual(
                winding_number((px + tx, py + ty), moved).winding, base.winding
            )

if __name__ == "__main__":
    unittest.main()
