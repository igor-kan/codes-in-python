from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class MatchStats:
    text_len: int
    pattern_len: int
    matches: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "knuth_morris_pratt_py_d64"
    version: int = 1
