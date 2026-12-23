from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class Assignment:
    min_cost: int
    assignment: Tuple[int, ...]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "hungarian_py_d1223"
    version: int = 1
