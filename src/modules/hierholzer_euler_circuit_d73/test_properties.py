import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        from collections import Counter
        rng = random.Random(7305)
        for _ in range(100):
            n = rng.randrange(1, 6)
            m = rng.randrange(0, 9)
            edges = []
            for _ in range(m):
                edges.append((rng.randrange(n), rng.randrange(n)))
            result = euler_circuit(n, edges)
            degree = [0] * n
            adjacency = [[] for _ in range(n)]
            for u, v in edges:
                degree[u] += 1
                degree[v] += 1
                adjacency[u].append(v)
                adjacency[v].append(u)
            expected_exists = all(value % 2 == 0 for value in degree)
            if any(degree):
                start = next(i for i in range(n) if degree[i] > 0)
                seen = {start}
                stack = [start]
                while stack:
                    current = stack.pop()
                    for neighbor in adjacency[current]:
                        if neighbor not in seen:
                            seen.add(neighbor)
                            stack.append(neighbor)
                expected_exists = expected_exists and all(
                    degree[i] == 0 or i in seen for i in range(n)
                )
            self.assertEqual(result.edge_count, m)
            self.assertEqual(result.exists, expected_exists)
            if not expected_exists:
                self.assertEqual(result.circuit, ())
            elif m == 0:
                self.assertEqual(result.circuit, ())
            else:
                self.assertEqual(len(result.circuit), m + 1)
                self.assertEqual(result.circuit[0], result.circuit[-1])
                traversed = Counter()
                for a, b in zip(result.circuit, result.circuit[1:]):
                    traversed[(min(a, b), max(a, b))] += 1
                original = Counter((min(u, v), max(u, v)) for u, v in edges)
                self.assertEqual(traversed, original)

if __name__ == "__main__":
    unittest.main()
