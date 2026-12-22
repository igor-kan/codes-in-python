from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SyntheticResult:
    quotient: Tuple[float, ...]
    remainder: float

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "synthetic_division_poly_d72"
    version: int = 1
