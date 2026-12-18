from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _luhn_require_digits(text: str) -> str:
    if not isinstance(text, str) or not text:
        raise ValidationError("digit string must be non-empty")
    for ch in text:
        if ch < "0" or ch > "9":
            raise ValidationError("only ASCII decimal digits are accepted")
    return text


def _luhn_payload_sum(payload: str) -> int:
    total = 0
    for index, ch in enumerate(reversed(payload)):
        digit = ord(ch) - ord("0")
        if index % 2 == 0:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total


def luhn_check_digit(payload: str) -> int:
    digits = _luhn_require_digits(payload)
    return (-_luhn_payload_sum(digits)) % 10


def luhn_validate(number: str) -> LuhnResult:
    digits = _luhn_require_digits(number)
    if len(digits) < 2:
        raise ValidationError("number must contain a payload and a check digit")
    payload = digits[:-1]
    expected = luhn_check_digit(payload)
    actual = ord(digits[-1]) - ord("0")
    return LuhnResult(
        valid=actual == expected,
        expected_check_digit=expected,
        length=len(digits),
    )
