from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SaddlebackResult:
    found: bool
    row: int
    col: int
    probes: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "saddleback_matrix_search_d73"
    version: int = 1
