import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7104)
        samples = [rng.randrange(0, 10000) for _ in range(120)]
        samples.extend([3524, 6174, 2111, 14, 9998, 1000, 7])
        for value in samples:
            text = f"{value:04d}"
            if len(set(text)) == 1:
                continue
            result = kaprekar_routine(value)
            self.assertEqual(result.value, value)
            self.assertEqual(result.path[0], value)
            self.assertEqual(result.path[-1], 6174)
            self.assertEqual(result.steps, len(result.path) - 1)
            self.assertLessEqual(result.steps, 7)
            for previous, following in zip(result.path, result.path[1:]):
                digits = sorted(f"{previous:04d}")
                expected = int("".join(reversed(digits))) - int("".join(digits))
                self.assertEqual(following, expected)

if __name__ == "__main__":
    unittest.main()
