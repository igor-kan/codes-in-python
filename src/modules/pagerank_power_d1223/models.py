from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class RankVector:
    scores: Tuple[float, ...]
    l1_delta: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "pagerank_power_d1223"
    version: int = 1
