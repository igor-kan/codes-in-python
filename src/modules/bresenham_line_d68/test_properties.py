import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6805)
        for _ in range(60):
            x0 = rng.randrange(-12, 13)
            y0 = rng.randrange(-12, 13)
            x1 = rng.randrange(-12, 13)
            y1 = rng.randrange(-12, 13)
            result = bresenham_line(x0, y0, x1, y1)
            points = result.points
            self.assertEqual(points[0], (x0, y0))
            self.assertEqual(points[-1], (x1, y1))
            self.assertEqual(len(points), max(abs(x1 - x0), abs(y1 - y0)) + 1)
            self.assertEqual(result.steps, len(points) - 1)
            self.assertEqual(len(set(points)), len(points))
            for (ax, ay), (bx, by) in zip(points, points[1:]):
                self.assertEqual(max(abs(bx - ax), abs(by - ay)), 1)

if __name__ == "__main__":
    unittest.main()
