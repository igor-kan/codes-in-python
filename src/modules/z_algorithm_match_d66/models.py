from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class ZMatchResult:
    matches: int
    positions: List[int]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "z_algorithm_match_d66"
    version: int = 1
