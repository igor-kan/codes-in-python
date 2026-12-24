from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class HullOutput:
    vertices: Tuple[Tuple[int, int], ...]
    area2x: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "convex_hull_py_d1224"
    version: int = 1
