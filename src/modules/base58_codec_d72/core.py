from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

_BASE58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
_BASE58_INDEX = {ch: index for index, ch in enumerate(_BASE58_ALPHABET)}


def base58_encode(data: bytes) -> str:
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise ValidationError("data must be a bytes-like object")
    raw = bytes(data)
    leading_zeros = 0
    while leading_zeros < len(raw) and raw[leading_zeros] == 0:
        leading_zeros += 1
    value = int.from_bytes(raw, "big")
    digits: List[str] = []
    while value > 0:
        value, remainder = divmod(value, 58)
        digits.append(_BASE58_ALPHABET[remainder])
    return "1" * leading_zeros + "".join(reversed(digits))


def base58_decode(text: str) -> bytes:
    if not isinstance(text, str):
        raise ValidationError("text must be a string")
    leading_ones = 0
    while leading_ones < len(text) and text[leading_ones] == "1":
        leading_ones += 1
    value = 0
    for ch in text:
        index = _BASE58_INDEX.get(ch)
        if index is None:
            raise ValidationError("invalid Base58 character")
        value = value * 58 + index
    if value == 0:
        body = b""
    else:
        body = value.to_bytes((value.bit_length() + 7) // 8, "big")
    return b"\x00" * leading_ones + body


def base58_stats(encoded: str) -> Base58Stats:
    if not isinstance(encoded, str):
        raise ValidationError("encoded text must be a string")
    for ch in encoded:
        if ch not in _BASE58_INDEX:
            raise ValidationError("invalid Base58 character")
    leading = 0
    while leading < len(encoded) and encoded[leading] == "1":
        leading += 1
    return Base58Stats(characters=len(encoded), leading_zeros=leading)
