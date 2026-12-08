import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6603)
        for _ in range(60):
            text = "".join(rng.choice("abc") for _ in range(rng.randrange(0, 25)))
            pattern = "".join(rng.choice("abc") for _ in range(rng.randrange(1, 5)))
            expected = [
                i
                for i in range(len(text) - len(pattern) + 1)
                if text[i:i + len(pattern)] == pattern
            ]
            result = z_search(pattern, text)
            self.assertEqual(result.positions, expected)
            self.assertEqual(result.matches, len(expected))
            z = z_values(text)
            self.assertEqual(z[0], 0)
            for i in range(1, len(text)):
                self.assertLessEqual(z[i], len(text) - i)

if __name__ == "__main__":
    unittest.main()
