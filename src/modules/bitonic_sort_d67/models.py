from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class BitonicResult:
    values: List[int]
    comparisons: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "bitonic_sort_d67"
    version: int = 1
