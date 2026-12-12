from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class NimResult:
    nim_sum: int
    winning: bool
    move_pile: int
    move_take: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "nim_sum_d70"
    version: int = 1
