from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class PolygonArea:
    area2: int
    orientation: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "shoelace_polygon_area_d68"
    version: int = 1
