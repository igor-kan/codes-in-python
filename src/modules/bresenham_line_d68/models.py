from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class LineRaster:
    points: List[Tuple[int, int]]
    steps: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "bresenham_line_d68"
    version: int = 1
