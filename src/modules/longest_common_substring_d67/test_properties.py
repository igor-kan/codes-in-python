import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6704)
        for _ in range(60):
            a = "".join(rng.choice("abc") for _ in range(rng.randrange(0, 20)))
            b = "".join(rng.choice("abc") for _ in range(rng.randrange(0, 20)))
            result = longest_common_substring(a, b)
            self.assertEqual(result.length, brute_common_substring_length(a, b))
            if result.length > 0:
                self.assertIn(result.text, a)
                self.assertIn(result.text, b)
                self.assertEqual(len(result.text), result.length)

if __name__ == "__main__":
    unittest.main()
