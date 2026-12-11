from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class PancakeResult:
    values: List[int]
    flips: List[int]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "pancake_sort_flips_d69"
    version: int = 1
