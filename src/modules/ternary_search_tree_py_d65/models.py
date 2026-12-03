from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class TSTStats:
    words: int
    nodes: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "ternary_search_tree_py_d65"
    version: int = 1
