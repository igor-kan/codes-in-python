from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _poly_require_coefficients(coefficients: List[float]) -> List[float]:
    if not isinstance(coefficients, (list, tuple)) or not coefficients:
        raise ValidationError("coefficients must be a non-empty sequence")
    converted: List[float] = []
    for item in coefficients:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise ValidationError("coefficients must be real numbers")
        value = float(item)
        if not math.isfinite(value):
            raise ValidationError("coefficients must be finite")
        converted.append(value)
    return converted


def _poly_require_point(value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValidationError("point must be a real number")
    converted = float(value)
    if not math.isfinite(converted):
        raise ValidationError("point must be finite")
    return converted


def poly_evaluate(coefficients: List[float], x: float) -> float:
    coeffs = _poly_require_coefficients(coefficients)
    point = _poly_require_point(x)
    accumulator = 0.0
    for coefficient in coeffs:
        accumulator = accumulator * point + coefficient
    return accumulator


def synthetic_divide(coefficients: List[float], root: float) -> SyntheticResult:
    coeffs = _poly_require_coefficients(coefficients)
    if len(coeffs) < 2:
        raise ValidationError("at least two coefficients are required")
    point = _poly_require_point(root)
    quotient: List[float] = [coeffs[0]]
    for coefficient in coeffs[1:-1]:
        quotient.append(coefficient + point * quotient[-1])
    remainder = coeffs[-1] + point * quotient[-1]
    cleaned = tuple(0.0 if value == 0.0 else value for value in quotient)
    return SyntheticResult(
        quotient=cleaned,
        remainder=0.0 if remainder == 0.0 else remainder,
    )
