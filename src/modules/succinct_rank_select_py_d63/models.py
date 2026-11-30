from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class BitVectorStats:
    length: int
    ones: int
    words: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "succinct_rank_select_py_d63"
    version: int = 1
