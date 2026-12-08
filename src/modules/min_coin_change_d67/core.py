from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def min_coin_change(coins: List[int], amount: int) -> CoinChangeResult:
    if amount < 0:
        raise ValidationError("amount must be non-negative")
    for coin in coins:
        if coin <= 0:
            raise ValidationError("coin denominations must be positive")
    inf = amount + 1
    best = [inf] * (amount + 1)
    choice = [-1] * (amount + 1)
    best[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value and best[value - coin] + 1 < best[value]:
                best[value] = best[value - coin] + 1
                choice[value] = coin
    if best[amount] >= inf:
        return CoinChangeResult(coins=-1, combination=[])
    combination: List[int] = []
    cur = amount
    while cur > 0:
        coin = choice[cur]
        combination.append(coin)
        cur -= coin
    combination.sort()
    return CoinChangeResult(coins=best[amount], combination=combination)


def brute_min_coins(coins: List[int], amount: int) -> int:
    dist = [-1] * (amount + 1)
    dist[0] = 0
    queue = [0]
    head = 0
    while head < len(queue):
        value = queue[head]
        head += 1
        for coin in coins:
            nxt = value + coin
            if nxt <= amount and dist[nxt] < 0:
                dist[nxt] = dist[value] + 1
                queue.append(nxt)
    return dist[amount]
