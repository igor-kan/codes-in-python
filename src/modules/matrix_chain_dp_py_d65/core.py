from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def matrix_chain_order(dims: List[int]) -> MatrixChainResult:
    n = len(dims) - 1
    if n <= 0:
        raise ValidationError("need at least one matrix")
    if any(dim <= 0 for dim in dims):
        raise ValidationError("dimensions must be positive")
    dp = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            best = None
            best_k = i
            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + dims[i] * dims[k + 1] * dims[j + 1]
                if best is None or cost < best:
                    best = cost
                    best_k = k
            dp[i][j] = best
            split[i][j] = best_k
    return MatrixChainResult(cost=dp[0][n - 1], split=split)


def matrix_chain_order_string(dims: List[int]) -> str:
    n = len(dims) - 1
    result = matrix_chain_order(dims)

    def build(i: int, j: int) -> str:
        if i == j:
            return "A" + str(i)
        k = result.split[i][j]
        return "(" + build(i, k) + "|" + build(k + 1, j) + ")"

    return build(0, n - 1)
