from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _egcd(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = _egcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def chinese_remainder(
    residues: List[int], moduli: List[int]
) -> CrtResult:
    if len(residues) != len(moduli):
        raise ValidationError("residues and moduli must have equal length")
    if not residues:
        raise ValidationError("at least one congruence is required")
    value = 0
    modulus = 1
    for r, m in zip(residues, moduli):
        if m <= 0:
            raise ValidationError("moduli must be positive")
        r %= m
        g, p, _ = _egcd(modulus, m)
        if (r - value) % g != 0:
            return CrtResult(value=0, modulus=0, consistent=False)
        step = ((r - value) // g * p) % (m // g)
        merged = modulus // g * m
        value = (value + modulus * step) % merged
        modulus = merged
    return CrtResult(value=value % modulus, modulus=modulus, consistent=True)
