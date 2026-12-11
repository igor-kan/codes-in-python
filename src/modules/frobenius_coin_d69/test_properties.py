import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        def reachable(coins, limit):
            ok = [False] * (limit + 1)
            ok[0] = True
            for value in range(1, limit + 1):
                for coin in coins:
                    if coin <= value and ok[value - coin]:
                        ok[value] = True
                        break
            return ok
        rng = random.Random(6903)
        pool = [2, 3, 4, 5, 7, 11, 13]
        for _ in range(30):
            k = rng.randrange(2, 5)
            coins = sorted(rng.sample(pool, k))
            common = 0
            for coin in coins:
                common = math.gcd(common, coin)
            if common != 1:
                continue
            res = frobenius_number(coins)
            limit = res.frobenius + 2 * coins[0] + 5
            ok = reachable(coins, limit)
            if res.frobenius >= 0:
                self.assertFalse(ok[res.frobenius])
            for value in range(res.frobenius + 1, limit + 1):
                self.assertTrue(ok[value])

if __name__ == "__main__":
    unittest.main()
