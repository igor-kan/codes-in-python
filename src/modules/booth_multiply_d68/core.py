from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def booth_multiply(multiplicand: int, multiplier: int) -> BoothResult:
    bits = max(multiplicand.bit_length(), multiplier.bit_length()) + 1
    product = 0
    steps = 0
    prev_bit = 0
    for i in range(bits):
        bit = (multiplier >> i) & 1
        if bit == 1 and prev_bit == 0:
            product -= multiplicand << i
            steps += 1
        elif bit == 0 and prev_bit == 1:
            product += multiplicand << i
            steps += 1
        prev_bit = bit
    steps += 1
    return BoothResult(product=product, steps=steps)
