from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class InversionResult:
    count: int
    sorted_values: List[int]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "count_inversions_merge_d66"
    version: int = 1
