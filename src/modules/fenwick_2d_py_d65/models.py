from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class Fenwick2DStats:
    rows: int
    cols: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "fenwick_2d_py_d65"
    version: int = 1
