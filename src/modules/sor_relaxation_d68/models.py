from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SorResult:
    solution: List[float]
    iterations: int
    residual: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "sor_relaxation_d68"
    version: int = 1
