from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class BfResult:
    has_neg_cycle: bool
    distances: Tuple[float, ...]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "bellman_ford_py_d1224"
    version: int = 1
