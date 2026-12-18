from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

_VERHOEFF_D: List[List[int]] = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    [1, 2, 3, 4, 0, 6, 7, 8, 9, 5],
    [2, 3, 4, 0, 1, 7, 8, 9, 5, 6],
    [3, 4, 0, 1, 2, 8, 9, 5, 6, 7],
    [4, 0, 1, 2, 3, 9, 5, 6, 7, 8],
    [5, 9, 8, 7, 6, 0, 4, 3, 2, 1],
    [6, 5, 9, 8, 7, 1, 0, 4, 3, 2],
    [7, 6, 5, 9, 8, 2, 1, 0, 4, 3],
    [8, 7, 6, 5, 9, 3, 2, 1, 0, 4],
    [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
]

_VERHOEFF_P: List[List[int]] = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    [1, 5, 7, 6, 2, 8, 3, 0, 9, 4],
    [5, 8, 0, 3, 7, 9, 6, 1, 4, 2],
    [8, 9, 1, 6, 0, 4, 3, 5, 2, 7],
    [9, 4, 5, 3, 1, 2, 6, 8, 7, 0],
    [4, 2, 8, 6, 5, 7, 3, 9, 0, 1],
    [2, 7, 9, 3, 8, 0, 6, 4, 1, 5],
    [7, 0, 4, 6, 9, 1, 3, 2, 5, 8],
]

_VERHOEFF_INV: List[int] = [0, 4, 3, 2, 1, 5, 6, 7, 8, 9]


def _verhoeff_require_digits(text: str) -> str:
    if not isinstance(text, str) or not text:
        raise ValidationError("digit string must be non-empty")
    for ch in text:
        if ch < "0" or ch > "9":
            raise ValidationError("only ASCII decimal digits are accepted")
    return text


def _verhoeff_checksum(digits: str, start_index: int) -> int:
    state = 0
    for offset, ch in enumerate(reversed(digits)):
        digit = ord(ch) - ord("0")
        position = (offset + start_index) % 8
        state = _VERHOEFF_D[state][_VERHOEFF_P[position][digit]]
    return state


def verhoeff_check_digit(payload: str) -> int:
    digits = _verhoeff_require_digits(payload)
    state = _verhoeff_checksum(digits, 1)
    return _VERHOEFF_INV[state]


def verhoeff_validate(number: str) -> VerhoeffResult:
    digits = _verhoeff_require_digits(number)
    if len(digits) < 2:
        raise ValidationError("number must contain a payload and a check digit")
    payload = digits[:-1]
    expected = verhoeff_check_digit(payload)
    actual = ord(digits[-1]) - ord("0")
    valid = _verhoeff_checksum(digits, 0) == 0 and actual == expected
    return VerhoeffResult(
        valid=valid,
        expected_check_digit=expected,
        length=len(digits),
    )
