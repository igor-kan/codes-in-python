import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6604)
        for _ in range(60):
            text = "".join(rng.choice("abcd") for _ in range(rng.randrange(0, 30)))
            pattern = "".join(rng.choice("abcd") for _ in range(rng.randrange(1, 6)))
            expected = [
                i
                for i in range(len(text) - len(pattern) + 1)
                if text[i:i + len(pattern)] == pattern
            ]
            result = horspool_search(pattern, text)
            self.assertEqual(result.positions, expected)
            self.assertEqual(result.matches, len(expected))

if __name__ == "__main__":
    unittest.main()
