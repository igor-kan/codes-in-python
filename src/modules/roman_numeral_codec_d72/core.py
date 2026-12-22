from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

_ROMAN_VALUES = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)

_ROMAN_DIGITS = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def roman_encode(number: int) -> str:
    if not isinstance(number, int) or isinstance(number, bool):
        raise ValidationError("number must be an integer")
    if number < 1 or number > 3999:
        raise ValidationError("number must lie between 1 and 3999")
    parts: List[str] = []
    remaining = number
    for value, symbol in _ROMAN_VALUES:
        count, remaining = divmod(remaining, value)
        if count:
            parts.append(symbol * count)
    return "".join(parts)


def roman_decode(text: str) -> int:
    if not isinstance(text, str) or not text:
        raise ValidationError("roman numeral must be a non-empty string")
    total = 0
    length = len(text)
    for index, ch in enumerate(text):
        value = _ROMAN_DIGITS.get(ch)
        if value is None:
            raise ValidationError("unknown roman numeral symbol")
        if index + 1 < length:
            next_value = _ROMAN_DIGITS.get(text[index + 1])
            if next_value is None:
                raise ValidationError("unknown roman numeral symbol")
            if value < next_value:
                total -= value
                continue
        total += value
    if total < 1 or total > 3999:
        raise ValidationError("roman numeral value out of range")
    if roman_encode(total) != text:
        raise ValidationError("roman numeral is not in canonical form")
    return total


def roman_roundtrip(number: int) -> RomanSummary:
    numeral = roman_encode(number)
    return RomanSummary(value=number, numeral=numeral, symbols=len(numeral))
