from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class LuDecomposition:
    lower: Tuple[Tuple[float, ...], ...]
    upper: Tuple[Tuple[float, ...], ...]
    permutation: Tuple[int, ...]
    swap_count: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "lu_pivot_determinant_d72"
    version: int = 1
