from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class MarriageResult:
    pairs: List[Tuple[int, int]]
    unmatched: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "stable_marriage_d67"
    version: int = 1
