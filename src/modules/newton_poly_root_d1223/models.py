from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class PolyRoot:
    x: float
    residual: float
    iters: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "newton_poly_root_d1223"
    version: int = 1
