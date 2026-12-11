from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class WindingResult:
    winding: int
    inside: bool

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "winding_number_polygon_d69"
    version: int = 1
