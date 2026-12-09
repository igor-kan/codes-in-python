from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class RootResult:
    root: float
    iterations: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "brent_root_d68"
    version: int = 1
