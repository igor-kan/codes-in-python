import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7301)
        for _ in range(80):
            rows = rng.randrange(1, 7)
            cols = rng.randrange(1, 7)
            row_steps = [0]
            for _ in range(rows - 1):
                row_steps.append(row_steps[-1] + rng.randrange(0, 4))
            col_steps = [0]
            for _ in range(cols - 1):
                col_steps.append(col_steps[-1] + rng.randrange(0, 4))
            base = rng.randrange(-5, 6)
            matrix = [
                [base + row_steps[i] + col_steps[j] for j in range(cols)]
                for i in range(rows)
            ]
            present = matrix[rng.randrange(rows)][rng.randrange(cols)]
            target = rng.choice([present, base + row_steps[-1] + col_steps[-1] + 1, base - 3])
            result = saddleback_search(matrix, target)
            matches = [
                (i, j)
                for i in range(rows)
                for j in range(cols)
                if matrix[i][j] == target
            ]
            self.assertEqual(result.found, bool(matches))
            self.assertLessEqual(result.probes, rows + cols)
            if result.found:
                self.assertEqual(matrix[result.row][result.col], target)
            else:
                self.assertEqual((result.row, result.col), (-1, -1))

if __name__ == "__main__":
    unittest.main()
