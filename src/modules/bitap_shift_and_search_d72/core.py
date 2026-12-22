from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def bitap_search(pattern: str, text: str) -> BitapResult:
    if not isinstance(pattern, str) or not isinstance(text, str):
        raise ValidationError("pattern and text must be strings")
    if not pattern:
        raise ValidationError("pattern must be non-empty")
    length = len(pattern)
    masks: Dict[str, int] = {}
    for index, ch in enumerate(pattern):
        masks[ch] = masks.get(ch, 0) | (1 << index)
    accept = 1 << (length - 1)
    state = 0
    positions: List[int] = []
    for index, ch in enumerate(text):
        state = ((state << 1) | 1) & masks.get(ch, 0)
        if state & accept:
            positions.append(index - length + 1)
    return BitapResult(
        positions=tuple(positions),
        pattern_length=length,
        text_length=len(text),
    )
