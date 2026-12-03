from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class AVLStats:
    size: int
    height: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "avl_tree_map_py_d65"
    version: int = 1
