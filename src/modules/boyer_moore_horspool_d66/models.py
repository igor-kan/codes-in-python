from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class HorspoolResult:
    matches: int
    positions: List[int]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "boyer_moore_horspool_d66"
    version: int = 1
