import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7304)
        for _ in range(80):
            n = rng.randrange(1, 8)
            m = rng.randrange(0, 13)
            edges = []
            for _ in range(m):
                u = rng.randrange(n)
                v = rng.randrange(n)
                w = rng.randrange(-5, 11)
                edges.append((u, v, w))
            result = prim_mst(n, edges)

            parent = list(range(n))

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            def union(a, b):
                ra, rb = find(a), find(b)
                if ra == rb:
                    return False
                parent[ra] = rb
                return True

            ref_total = 0
            ref_count = 0
            for u, v, w in sorted(edges, key=lambda item: item[2]):
                if union(u, v):
                    ref_total += w
                    ref_count += 1
            self.assertEqual(result.total_weight, ref_total)
            self.assertEqual(len(result.edges), ref_count)
            self.assertEqual(result.connected, ref_count == n - 1)

            forest_parent = list(range(n))

            def forest_find(x):
                while forest_parent[x] != x:
                    forest_parent[x] = forest_parent[forest_parent[x]]
                    x = forest_parent[x]
                return x

            chosen_sum = 0
            for u, v, w in result.edges:
                self.assertTrue(0 <= u < n and 0 <= v < n)
                ru = forest_find(u)
                rv = forest_find(v)
                self.assertNotEqual(ru, rv)
                forest_parent[ru] = rv
                chosen_sum += w
            self.assertEqual(chosen_sum, result.total_weight)

if __name__ == "__main__":
    unittest.main()
