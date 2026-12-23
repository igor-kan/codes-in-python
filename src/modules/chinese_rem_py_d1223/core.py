from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _egcd(a: int, b: int) -> Tuple[int, int, int]:
    if a == 0:
        return b, 0, 1
    g, x1, y1 = _egcd(b % a, a)
    return g, y1 - (b // a) * x1, x1


def crt_solve(congs: List[Congruence]) -> Optional[Congruence]:
    if not congs:
        raise ValidationError("empty congruence list")
    r, m = congs[0].rem % congs[0].mod, congs[0].mod
    for cg in congs[1:]:
        a, n = cg.rem % cg.mod, cg.mod
        g, p, _ = _egcd(m, n)
        if (a - r) % g != 0:
            return None
        lcm = m // g * n
        step = ((a - r) // g) * p % (n // g)
        r = (r + m * step) % lcm
        m = lcm
    return Congruence(rem=r, mod=m)
