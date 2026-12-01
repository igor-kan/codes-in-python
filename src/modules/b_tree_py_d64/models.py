from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class BTreeStats:
    size: int
    height: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "b_tree_py_d64"
    version: int = 1
