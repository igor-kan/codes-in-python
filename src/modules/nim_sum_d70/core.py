from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def analyze_nim(piles: List[int]) -> NimResult:
    if not piles:
        raise ValidationError("pile list must be non-empty")
    for pile in piles:
        if pile < 0:
            raise ValidationError("pile sizes must be non-negative")
    nim_sum = 0
    for pile in piles:
        nim_sum ^= pile
    if nim_sum == 0:
        return NimResult(nim_sum=0, winning=False, move_pile=-1, move_take=0)
    for index, pile in enumerate(piles):
        target = pile ^ nim_sum
        if target < pile:
            return NimResult(
                nim_sum=nim_sum,
                winning=True,
                move_pile=index,
                move_take=pile - target,
            )
    return NimResult(nim_sum=nim_sum, winning=True, move_pile=-1, move_take=0)


def apply_move(piles: List[int], pile_index: int, take: int) -> List[int]:
    if pile_index < 0 or pile_index >= len(piles):
        raise ValidationError("pile index out of range")
    if take <= 0 or take > piles[pile_index]:
        raise ValidationError("take amount is outside the pile")
    result = list(piles)
    result[pile_index] -= take
    return result
