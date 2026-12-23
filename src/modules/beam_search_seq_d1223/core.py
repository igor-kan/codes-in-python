from typing import Dict, List, Optional, Tuple
import heapq
import math
from models import *
from exceptions import ValidationError

def beam_search_decode(step_logp: List[List[float]], width: int) -> List[BeamHyp]:
    if not step_logp or width <= 0:
        raise ValidationError("invalid beam inputs")
    beams = [BeamHyp(tokens=(), score=0.0)]
    for row in step_logp:
        cands: List[BeamHyp] = []
        for b in beams:
            for tok, lp in enumerate(row):
                cands.append(BeamHyp(tokens=b.tokens + (tok,), score=b.score + lp))
        cands.sort(key=lambda h: h.score, reverse=True)
        beams = cands[:width]
    return beams
