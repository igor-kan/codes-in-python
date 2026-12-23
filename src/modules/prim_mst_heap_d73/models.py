from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class MstResult:
    total_weight: int
    edges: Tuple[Tuple[int, int, int], ...]
    connected: bool

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "prim_mst_heap_d73"
    version: int = 1
