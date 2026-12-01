from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SegmentStats:
    n: int
    size: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "segment_tree_lazy_py_d64"
    version: int = 1
