from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class BeamHyp:
    tokens: Tuple[int, ...]
    score: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "beam_search_seq_d1223"
    version: int = 1
