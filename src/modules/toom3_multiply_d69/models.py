from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class ToomResult:
    product: int
    levels: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "toom3_multiply_d69"
    version: int = 1
