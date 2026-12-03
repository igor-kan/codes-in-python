import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6502)
        fw = Fenwick2D(12, 9)
        grid = [[0] * 9 for _ in range(12)]
        for _ in range(400):
            row = rng.randrange(12)
            col = rng.randrange(9)
            if rng.randrange(2) == 0:
                delta = rng.randrange(-9, 10)
                fw.update(row, col, delta)
                grid[row][col] += delta
            else:
                value = rng.randrange(-50, 50)
                fw.set(row, col, value)
                grid[row][col] = value
            r1 = rng.randrange(13)
            r2 = rng.randrange(r1, 13)
            c1 = rng.randrange(10)
            c2 = rng.randrange(c1, 10)
            expected = sum(grid[i][j] for i in range(r1, r2) for j in range(c1, c2))
            self.assertEqual(fw.rect(r1, c1, r2, c2), expected)
            self.assertEqual(fw.point(row, col), grid[row][col])

if __name__ == "__main__":
    unittest.main()
