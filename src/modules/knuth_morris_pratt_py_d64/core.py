from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def build_lps(pattern: str) -> List[int]:
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps


def kmp_search(text: str, pattern: str) -> List[int]:
    if pattern == "":
        return []
    lps = build_lps(pattern)
    out: List[int] = []
    i = 0
    j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                out.append(i - j)
                j = lps[j - 1]
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1
    return out


def kmp_contains(text: str, pattern: str) -> bool:
    return len(kmp_search(text, pattern)) > 0


def kmp_stats(text: str, pattern: str) -> MatchStats:
    return MatchStats(text_len=len(text), pattern_len=len(pattern), matches=len(kmp_search(text, pattern)))
