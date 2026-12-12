from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class RankResult:
    rank: int
    size: int


@dataclass(frozen=True)
class UnrankResult:
    perm: List[int]
    size: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "permutation_rank_d70"
    version: int = 1
