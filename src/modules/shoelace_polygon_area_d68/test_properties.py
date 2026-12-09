import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6806)
        for _ in range(40):
            n = rng.randrange(3, 9)
            points = [(rng.randrange(-10, 11), rng.randrange(-10, 11)) for _ in range(n)]
            base = shoelace_area(points)
            self.assertGreaterEqual(base.area2, 0)
            tx = rng.randrange(-5, 6)
            ty = rng.randrange(-5, 6)
            shifted = shoelace_area([(x + tx, y + ty) for x, y in points])
            self.assertEqual(shifted.area2, base.area2)
            flipped = shoelace_area(list(reversed(points)))
            self.assertEqual(flipped.area2, base.area2)
            self.assertEqual(flipped.orientation, -base.orientation)

if __name__ == "__main__":
    unittest.main()
