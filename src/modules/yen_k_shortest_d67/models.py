from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class PathCost:
    path: List[int]
    cost: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "yen_k_shortest_d67"
    version: int = 1
