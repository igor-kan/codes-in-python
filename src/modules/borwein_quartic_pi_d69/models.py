from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class PiResult:
    pi: float
    iterations: int
    error: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "borwein_quartic_pi_d69"
    version: int = 1
