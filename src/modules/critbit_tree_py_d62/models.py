from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class CritBitStats:
    keys: int
    nodes: int
    depth: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "critbit_tree_py_d62"
    version: int = 1
