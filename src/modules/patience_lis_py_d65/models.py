from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class LISResult:
    length: int
    sequence: List[int]

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "patience_lis_py_d65"
    version: int = 1
