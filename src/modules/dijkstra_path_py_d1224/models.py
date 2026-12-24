from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class ShortestRoute:
    distance: float
    path: Tuple[int, ...]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "dijkstra_path_py_d1224"
    version: int = 1
