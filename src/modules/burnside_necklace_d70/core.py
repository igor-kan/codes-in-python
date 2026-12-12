from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def _validate_beads(beads: int, colors: int) -> None:
    if beads < 1:
        raise ValidationError("bead count must be positive")
    if colors < 1:
        raise ValidationError("color count must be positive")


def _rotation_total(beads: int, colors: int) -> int:
    total = 0
    for shift in range(beads):
        total += colors ** math.gcd(beads, shift)
    return total


def count_necklaces(beads: int, colors: int) -> int:
    _validate_beads(beads, colors)
    return _rotation_total(beads, colors) // beads


def count_bracelets(beads: int, colors: int) -> int:
    _validate_beads(beads, colors)
    rotations = _rotation_total(beads, colors)
    if beads % 2 == 1:
        reflections = beads * colors ** ((beads + 1) // 2)
    else:
        half = beads // 2
        reflections = half * (colors ** half + colors ** (half + 1))
    return (rotations + reflections) // (2 * beads)


def necklace_summary(beads: int, colors: int) -> NecklaceResult:
    return NecklaceResult(
        necklaces=count_necklaces(beads, colors),
        bracelets=count_bracelets(beads, colors),
        size=beads,
        colors=colors,
    )
