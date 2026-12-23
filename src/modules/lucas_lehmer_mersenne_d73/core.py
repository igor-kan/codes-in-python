from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def lucas_lehmer(p: int) -> LucasLehmerResult:
    if isinstance(p, bool) or not isinstance(p, int):
        raise ValidationError("exponent must be an integer")
    if p < 2:
        raise ValidationError("exponent must be at least 2")
    mersenne = (1 << p) - 1
    if p == 2:
        return LucasLehmerResult(exponent=2, mersenne=3, iterations=0, is_prime=True)
    if p % 2 == 0:
        return LucasLehmerResult(
            exponent=p,
            mersenne=mersenne,
            iterations=0,
            is_prime=False,
        )
    residue = 4
    iterations = 0
    for _ in range(p - 2):
        residue = (residue * residue - 2) % mersenne
        iterations += 1
    return LucasLehmerResult(
        exponent=p,
        mersenne=mersenne,
        iterations=iterations,
        is_prime=(residue == 0),
    )
