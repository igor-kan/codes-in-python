from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def borwein_pi(iterations: int) -> PiResult:
    if iterations < 1:
        raise ValidationError("iterations must be positive")
    root_two = math.sqrt(2.0)
    aggregate = 6.0 - 4.0 * root_two
    seed = root_two - 1.0
    for step in range(iterations):
        fourth_root = (1.0 - seed ** 4) ** 0.25
        next_seed = (1.0 - fourth_root) / (1.0 + fourth_root)
        factor = (1.0 + next_seed) ** 4
        correction = (2 ** (2 * step + 3)) * next_seed * (
            1.0 + next_seed + next_seed * next_seed
        )
        aggregate = aggregate * factor - correction
        seed = next_seed
    pi_value = 1.0 / aggregate
    return PiResult(
        pi=pi_value,
        iterations=iterations,
        error=abs(pi_value - math.pi),
    )
