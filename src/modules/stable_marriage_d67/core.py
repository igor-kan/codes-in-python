from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def stable_marriage(
    prefs_a: List[List[int]], prefs_b: List[List[int]]
) -> MarriageResult:
    n = len(prefs_a)
    if len(prefs_b) != n:
        raise ValidationError("both sides must have equal size")
    target = list(range(n))
    for pref in prefs_a:
        if sorted(pref) != target:
            raise ValidationError("each proposer list must be a permutation")
    for pref in prefs_b:
        if sorted(pref) != target:
            raise ValidationError("each receiver list must be a permutation")
    rank_b = [[0] * n for _ in range(n)]
    for receiver in range(n):
        for pos, proposer in enumerate(prefs_b[receiver]):
            rank_b[receiver][proposer] = pos
    next_choice = [0] * n
    partner_a = [-1] * n
    partner_b = [-1] * n
    free = list(range(n))
    while free:
        proposer = free.pop()
        if next_choice[proposer] >= n:
            continue
        receiver = prefs_a[proposer][next_choice[proposer]]
        next_choice[proposer] += 1
        current = partner_b[receiver]
        if current == -1:
            partner_b[receiver] = proposer
            partner_a[proposer] = receiver
        elif rank_b[receiver][proposer] < rank_b[receiver][current]:
            partner_b[receiver] = proposer
            partner_a[proposer] = receiver
            partner_a[current] = -1
            free.append(current)
        else:
            free.append(proposer)
    pairs = [(p, partner_a[p]) for p in range(n) if partner_a[p] >= 0]
    unmatched = sum(1 for p in range(n) if partner_a[p] < 0)
    return MarriageResult(pairs=pairs, unmatched=unmatched)


def has_blocking_pair(
    prefs_a: List[List[int]],
    prefs_b: List[List[int]],
    pairs: List[Tuple[int, int]],
) -> bool:
    n = len(prefs_a)
    rank_a = [[0] * n for _ in range(n)]
    rank_b = [[0] * n for _ in range(n)]
    for a in range(n):
        for pos, b in enumerate(prefs_a[a]):
            rank_a[a][b] = pos
    for b in range(n):
        for pos, a in enumerate(prefs_b[b]):
            rank_b[b][a] = pos
    partner_a = [-1] * n
    partner_b = [-1] * n
    for a, b in pairs:
        partner_a[a] = b
        partner_b[b] = a
    for a in range(n):
        b = partner_a[a]
        if b < 0:
            continue
        for candidate in prefs_a[a][: rank_a[a][b]]:
            other = partner_b[candidate]
            if other < 0 or rank_b[candidate][a] < rank_b[candidate][other]:
                return True
    return False
