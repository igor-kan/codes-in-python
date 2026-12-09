from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class BoothResult:
    product: int
    steps: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "booth_multiply_d68"
    version: int = 1
