from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

from exceptions import InvariantError


def _kaprekar_step(value: int) -> int:
    digits = list(f"{value:04d}")
    digits.sort()
    ascending = int("".join(digits))
    descending = int("".join(reversed(digits)))
    return descending - ascending


def kaprekar_routine(value: int) -> KaprekarResult:
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValidationError("value must be an integer")
    if value < 0 or value > 9999:
        raise ValidationError("value must lie between 0 and 9999")
    text = f"{value:04d}"
    if len(set(text)) == 1:
        raise ValidationError("repdigit values converge to zero instead of 6174")
    path = [value]
    current = value
    while current != 6174:
        current = _kaprekar_step(current)
        path.append(current)
        if len(path) > 16:
            raise InvariantError("Kaprekar iteration failed to converge")
    return KaprekarResult(value=value, steps=len(path) - 1, path=tuple(path))
