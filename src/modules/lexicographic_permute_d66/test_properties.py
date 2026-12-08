import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import itertools
        for n in range(0, 7):
            base = list(range(n))
            perms = list(itertools.permutations(base))
            current = list(base)
            for index, expected in enumerate(perms):
                self.assertEqual(tuple(current), expected)
                self.assertEqual(permutation_rank(current), index)
                self.assertEqual(kth_permutation(n, index), list(expected))
                step = next_permutation(current)
                if index + 1 < len(perms):
                    self.assertFalse(step.is_last)
                    current = step.values
                else:
                    self.assertTrue(step.is_last)

if __name__ == "__main__":
    unittest.main()
