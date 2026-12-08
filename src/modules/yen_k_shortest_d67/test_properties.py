import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6703)
        for _ in range(40):
            n = rng.randrange(2, 6)
            edges = []
            for u in range(n):
                for v in range(n):
                    if u != v and rng.random() < 0.45:
                        edges.append((u, v, rng.randrange(1, 6)))
            source = rng.randrange(n)
            target = rng.randrange(n)
            k = rng.randrange(1, 6)
            expected = brute_path_costs(n, edges, source, target)[:k]
            result = yen_k_shortest(n, edges, source, target, k)
            self.assertEqual([p.cost for p in result], expected)
            for path in result:
                self.assertEqual(path.path[0], source)
                self.assertEqual(path.path[-1], target)
                self.assertEqual(len(set(path.path)), len(path.path))

if __name__ == "__main__":
    unittest.main()
