import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6707)
        for _ in range(60):
            coin_count = rng.randrange(0, 5)
            coins = [rng.randrange(1, 9) for _ in range(coin_count)]
            amount = rng.randrange(0, 26)
            result = min_coin_change(coins, amount)
            expected = brute_min_coins(coins, amount)
            self.assertEqual(result.coins, expected)
            if expected < 0:
                self.assertEqual(result.combination, [])
            else:
                self.assertEqual(len(result.combination), expected)
                self.assertEqual(sum(result.combination), amount)
                for coin in result.combination:
                    self.assertIn(coin, coins)

if __name__ == "__main__":
    unittest.main()
