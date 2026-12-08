from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

@dataclass(frozen=True)
class SelectResult:
    value: int
    comparisons: int

@dataclass(frozen=True)
class ModuleMeta:
    slug: str = "median_of_medians_d67"
    version: int = 1
