from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _require_strings(a: str, b: str) -> None:
    if not isinstance(a, str) or not isinstance(b, str):
        raise ValidationError("inputs must be strings")


def _jaro_window(len_a: int, len_b: int) -> int:
    width = max(len_a, len_b) // 2 - 1
    return width if width > 0 else 0


def jaro_similarity(a: str, b: str) -> float:
    _require_strings(a, b)
    if a == b:
        return 1.0
    len_a = len(a)
    len_b = len(b)
    if len_a == 0 or len_b == 0:
        return 0.0
    window = _jaro_window(len_a, len_b)
    matched_a = [False] * len_a
    matched_b = [False] * len_b
    matches = 0
    for i in range(len_a):
        low = max(0, i - window)
        high = min(i + window + 1, len_b)
        for j in range(low, high):
            if not matched_b[j] and a[i] == b[j]:
                matched_a[i] = True
                matched_b[j] = True
                matches += 1
                break
    if matches == 0:
        return 0.0
    transpositions = 0
    cursor = 0
    for i in range(len_a):
        if matched_a[i]:
            while not matched_b[cursor]:
                cursor += 1
            if a[i] != b[cursor]:
                transpositions += 1
            cursor += 1
    transpositions //= 2
    return (
        matches / len_a
        + matches / len_b
        + (matches - transpositions) / matches
    ) / 3.0


def _common_prefix(a: str, b: str) -> int:
    count = 0
    limit = min(4, len(a), len(b))
    while count < limit and a[count] == b[count]:
        count += 1
    return count


def jaro_winkler_similarity(a: str, b: str) -> float:
    return jaro_winkler_summary(a, b).winkler


def jaro_winkler_summary(a: str, b: str) -> JaroWinklerResult:
    jaro = jaro_similarity(a, b)
    prefix = _common_prefix(a, b)
    if jaro <= 0.7:
        winkler = jaro
    else:
        winkler = jaro + prefix * 0.1 * (1.0 - jaro)
    return JaroWinklerResult(jaro=jaro, winkler=winkler, prefix=prefix)
