import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6504)
        n = 40
        ds = DisjointSet(n)
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for _ in range(500):
            a = rng.randrange(n)
            b = rng.randrange(n)
            root_a = find(a)
            root_b = find(b)
            expected = root_a != root_b
            self.assertEqual(ds.union(a, b), expected)
            if expected:
                parent[root_b] = root_a
            self.assertEqual(ds.connected(a, b), find(a) == find(b))
        components = len({find(i) for i in range(n)})
        self.assertEqual(ds.stats().components, components)
        total = sum(len(group) for group in ds.groups())
        self.assertEqual(total, n)

if __name__ == "__main__":
    unittest.main()
