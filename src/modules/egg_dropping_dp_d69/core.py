from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def egg_drop_min_trials(eggs: int, floors: int) -> EggResult:
    if eggs <= 0:
        raise ValidationError("egg count must be positive")
    if floors < 0:
        raise ValidationError("floor count must be non-negative")
    cover = [0] * (eggs + 1)
    trials = 0
    while cover[eggs] < floors:
        trials += 1
        previous = 0
        for egg in range(1, eggs + 1):
            old = cover[egg]
            cover[egg] = old + previous + 1
            previous = old
    return EggResult(trials=trials, capacity=cover[eggs])
